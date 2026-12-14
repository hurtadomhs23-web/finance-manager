import unittest
from decimal import Inexact, Rounded, localcontext
from unittest.mock import Mock, patch

from finance_manager import main
from finance_manager.cli import run


class CliTests(unittest.TestCase):
    def run_session(self, *responses: str | BaseException) -> tuple[int, list[str]]:
        pending_responses = iter(responses)
        output: list[str] = []

        def read(prompt: str) -> str:
            response = next(pending_responses, None)
            if response is None:
                self.fail(f"Unexpected prompt: {prompt}")
            if isinstance(response, BaseException):
                raise response
            return response

        status = run(read, output.append)
        self.assertIsNone(next(pending_responses, None))
        return status, output

    def test_registers_both_kinds_and_shows_ordered_history_and_totals(self) -> None:
        status, output = self.run_session(
            "1",
            " 0.1000 ",
            "  Sueldo  fijo  ",
            "2",
            "0.2",
            "Comida",
            "3",
            "4",
            "5",
            "6",
        )

        self.assertEqual(status, 0)
        self.assertEqual(output.count("Movimiento registrado."), 2)
        income = "Ingreso | S/. 0.10 | Sueldo  fijo"
        expense = "Gasto | S/. 0.20 | Comida"
        self.assertLess(output.index(income), output.index(expense))
        self.assertIn("Ingresos: S/. 0.10", output)
        self.assertIn("Gastos: S/. 0.20", output)
        self.assertEqual(output.count("Saldo: S/. -0.10"), 2)

    def test_shows_empty_history_and_zero_totals_in_a_new_session(self) -> None:
        self.run_session("1", "12", "Sueldo", "6")
        status, output = self.run_session("3", "4", "5", "6")

        self.assertEqual(status, 0)
        self.assertIn("El historial está vacío.", output)
        self.assertIn("Ingresos: S/. 0.00", output)
        self.assertIn("Gastos: S/. 0.00", output)
        self.assertEqual(output.count("Saldo: S/. 0.00"), 2)

    def test_blank_and_unknown_menu_options_can_be_retried(self) -> None:
        status, output = self.run_session("  ", "7", " 6 ")

        self.assertEqual(status, 0)
        self.assertEqual(
            output.count("Opción inválida. Elige un número del 1 al 6."), 2
        )

    def test_rejects_invalid_amount_syntax_before_asking_for_category(self) -> None:
        for amount in (
            "",
            "  ",
            "mañana",
            "1e2",
            "1,23",
            "1,234.56",
            "1.234,56",
            "1_000",
            "1 000",
            "+1",
            "-1",
            "-0.00",
            ".5",
            "1.",
            "١٢",
            "NaN",
            "sNaN",
            "Infinity",
        ):
            with self.subTest(amount=amount):
                status, output = self.run_session("1", amount, "3", "6")

                self.assertEqual(status, 0)
                self.assertTrue(
                    any(line.startswith("Importe inválido") for line in output)
                )
                self.assertIn("El historial está vacío.", output)

    def test_rejected_or_cancelled_registrations_leave_prior_state_intact(self) -> None:
        status, output = self.run_session(
            "1",
            "0.0100",
            "Sueldo",
            "1",
            "0",
            "Cero",
            "2",
            "1.2301",
            "Subcéntimo",
            "2",
            "0.01",
            "  ",
            "2",
            "cancelar",
            "3",
            "4",
            "6",
        )

        self.assertEqual(status, 0)
        self.assertEqual(output.count("Movimiento registrado."), 1)
        self.assertEqual(
            sum(line.startswith("Movimiento rechazado.") for line in output), 3
        )
        self.assertIn("Registro cancelado.", output)
        entries = [line for line in output if line.startswith(("Ingreso |", "Gasto |"))]
        self.assertEqual(entries, ["Ingreso | S/. 0.01 | Sueldo"])
        self.assertIn("Saldo: S/. 0.01", output)

    def test_presents_large_amounts_and_residual_cent_exactly(self) -> None:
        whole = "1" + "0" * 5000
        income = f"{whole}.0100"
        with localcontext() as context:
            context.prec = 2
            context.traps[Inexact] = True
            context.traps[Rounded] = True
            status, output = self.run_session(
                "1", income, "Trabajo", "2", whole, "Viaje", "3", "5", "6"
            )

        self.assertEqual(status, 0)
        self.assertIn(f"Ingreso | S/. {whole}.01 | Trabajo", output)
        self.assertIn(f"Gasto | S/. {whole}.00 | Viaje", output)
        self.assertIn(f"Ingresos: S/. {whole}.01", output)
        self.assertIn(f"Gastos: S/. {whole}.00", output)
        self.assertIn("Saldo: S/. 0.01", output)

    def test_eof_and_keyboard_interrupt_exit_without_registering_partial_input(
        self,
    ) -> None:
        for exception, expected_status in ((EOFError, 0), (KeyboardInterrupt, 130)):
            for responses in ((), ("1",), ("2", "5.00")):
                with (
                    self.subTest(exception=exception, responses=responses),
                    patch("finance_manager.cli.register_transaction") as register,
                ):
                    status, output = self.run_session(*responses, exception())

                    self.assertEqual(status, expected_status)
                    register.assert_not_called()
                    self.assertNotIn("Movimiento registrado.", output)

    def test_main_propagates_the_session_status(self) -> None:
        with (
            patch("builtins.input", side_effect=KeyboardInterrupt),
            patch("builtins.print"),
        ):
            self.assertEqual(main(), 130)

    def test_interrupting_the_exit_message_returns_130(self) -> None:
        for response in ("6", EOFError()):
            for second_interrupt in (None, KeyboardInterrupt()):
                with self.subTest(response=response, second_interrupt=second_interrupt):
                    read = Mock(side_effect=[response])
                    write = Mock(
                        side_effect=[None, KeyboardInterrupt(), second_interrupt]
                    )

                    self.assertEqual(run(read, write), 130)
