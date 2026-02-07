from infrastructure.container import Container
from presentation.menu import Menu


def main() -> None:
    container = Container()
    menu = Menu(
        auth_service=container.auth_service,
        pet_service=container.pet_service,
        sales_service=container.sales_service,
    )
    menu.run()


if __name__ == "__main__":
    main()
