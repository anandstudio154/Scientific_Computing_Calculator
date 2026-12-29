import flet as ft
import time
import flet_video as fv
from sympy import sympify, Eq, solve, symbols, factor, expand, diff, integrate
def main(page:ft.Page):
    page.title = "Advanced Calculator"
    result = ft.Text(value="Result will appear here!",color="white",size=25,no_wrap=False,expand=True)
    exp = ft.TextField(label="Type Here the input",color=ft.Colors.WHITE,text_size=20)
    def solve_exp(a):
        try:
            result.value = f"{eval(exp.value)}"
            page.update()
        except Exception:
            result.value = "Invalid Format"
            page.update()
    def solve_eqn(a):
        expr = exp.value
        try:
            equations = expr.split(';')
            eqs = []
            variables = set()
            for eq in equations:
                if '=' in eq:
                    lhs, rhs = eq.split('=')
                    eqs.append(Eq(sympify(lhs), sympify(rhs)))
                    variables.update(sympify(lhs).free_symbols)
                    variables.update(sympify(rhs).free_symbols)
                else:
                    result.value = "Invalid Equation Format"
                    page.update()           
            solution = solve(eqs, *variables)
            result.value = f"Solution: {solution}"
            page.update()
        except Exception as e:
            result.value = "Error: Invalid equations"
            page.update()
    def factor_exp(a):
        expr = sympify(exp.value)
        try:
            result.value = f"{factor(expr)}"
            page.update()
        except Exception:
            result.value = "Invalid Expression"
            page.update()
    def expand_exp(a):
        try:
            result.value = f"{expand(sympify(exp.value))}"
            page.update()
        except Exception:
            result.value = "Invalid expression"
            page.update()
    def differentiate_exp(a):
        try:
            result.value = f"{diff(sympify(exp.value))}"
            page.update()
        except Exception:
            result.value = "Invalid Format"
            page.update()
    def integrate_exp(a):
        try:
            result.value = f"{integrate(sympify(exp.value))}"
            page.update()
        except Exception:
            result.value = "Invalid Format"
            page.update()
    def clear_exp(a):
        exp.value = ""
        page.update()
    calc = ft.Row(
            controls=[
                ft.ElevatedButton(text="Simplify",on_click=solve_exp),
                ft.ElevatedButton(text="Solve Equation",on_click=solve_eqn),
                ft.ElevatedButton(text="Factorize",on_click=factor_exp),
                ft.ElevatedButton(text="Expand",on_click=expand_exp),
                ft.ElevatedButton(text="Differentiate",on_click=differentiate_exp),
                ft.ElevatedButton(text="Integrate",on_click=integrate_exp),
                ft.ElevatedButton(text="Clear",on_click=clear_exp)
            ])
    Calc_layout=ft.Container(
        width=900,
        bgcolor=ft.Colors.BLACK,
        border_radius=ft.border_radius.all(20),
        padding=20,
        alignment=ft.alignment.center,
        content = ft.Column(
            controls=[
                result,
                exp,
                calc
            ],
            alignment=ft.alignment.center
        ))
    def show_main(e):
        time.sleep(2.5)
        page.clean()
        page.add(Calc_layout)
        page.update()
    video = fv.Video(
    playlist = [fv.VideoMedia("Animation.mp4")],
    expand=True,
    autoplay=True,
    on_completed=show_main)
    page.window.full_screen=False
    page.add(video)
    page.update()
ft.app(target=main)
