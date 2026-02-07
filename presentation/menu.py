from __future__ import annotations

from domain.enums import PetType, Role
from domain.pet import Pet
from domain.user import User
from services.interfaces import IAuthService, IPetService, ISalesService


class Menu:
    def __init__(
        self,
        auth_service: IAuthService,
        pet_service: IPetService,
        sales_service: ISalesService,
    ) -> None:
        self._auth_service = auth_service
        self._pet_service = pet_service
        self._sales_service = sales_service

    def run(self) -> None:
        print("=" * 40)
        print("  Prodavnica kucnih ljubimaca")
        print("=" * 40)
        while True:
            user = self._login_menu()
            if user is None:
                break
            if user.role == Role.MANAGER:
                self._manager_menu(user)
            else:
                self._seller_menu(user)

    # ---- Login ----

    def _login_menu(self) -> User | None:
        print("\n--- Prijava ---")
        print("(unesite 'q' za izlaz)")
        username = input("Korisnicko ime: ").strip()
        if username.lower() == "q":
            return None
        password = input("Lozinka: ").strip()
        user = self._auth_service.authenticate(username, password)
        if user is None:
            print("Pogresno korisnicko ime ili lozinka!")
            return self._login_menu()
        print(f"Dobrodosli, {user.full_name} ({user.role.value})!")
        return user

    # ---- Manager ----

    def _manager_menu(self, user: User) -> None:
        while True:
            print("\n--- Meni menadzera ---")
            print("1. Dodaj novog ljubimca")
            print("2. Pregledaj sve ljubimce")
            print("3. Pregledaj fiskalne racune")
            print("0. Odjavi se")
            choice = input("Izbor: ").strip()

            if choice == "1":
                self._add_pet()
            elif choice == "2":
                self._list_all_pets()
            elif choice == "3":
                self._list_receipts()
            elif choice == "0":
                print("Odjavljeni ste.")
                break
            else:
                print("Nevazeci izbor.")

    def _add_pet(self) -> None:
        print("\n--- Dodavanje ljubimca ---")
        try:
            latin_name = input("Latinski naziv: ").strip()
            name = input("Ime: ").strip()
            print("Tip: 1-Sisar, 2-Gmizavac, 3-Glodar")
            type_choice = input("Tip (1/2/3): ").strip()
            type_map = {"1": PetType.MAMMAL, "2": PetType.REPTILE, "3": PetType.RODENT}
            pet_type = type_map.get(type_choice)
            if pet_type is None:
                print("Nevazeci tip!")
                return
            price = float(input("Prodajna cena: ").strip())

            all_pets = self._pet_service.get_all()
            new_id = max((p.id for p in all_pets), default=0) + 1

            pet = Pet(
                id=new_id,
                latin_name=latin_name,
                name=name,
                type=pet_type,
                price=price,
            )
            self._pet_service.add_pet(pet)
            print(f"Ljubimac '{name}' je uspesno dodat.")
        except ValueError as e:
            print(f"Greska: {e}")

    def _list_all_pets(self) -> None:
        pets = self._pet_service.get_all()
        if not pets:
            print("Nema ljubimaca.")
            return
        print(f"\n{'ID':<4} {'Ime':<12} {'Latinski':<28} {'Tip':<10} {'Cena':<10} {'Prodat'}")
        print("-" * 72)
        for p in pets:
            status = "Da" if p.is_sold else "Ne"
            print(f"{p.id:<4} {p.name:<12} {p.latin_name:<28} {p.type.value:<10} {p.price:<10.2f} {status}")

    def _list_receipts(self) -> None:
        receipts = self._sales_service.get_all_receipts()
        if not receipts:
            print("Nema izdatih racuna.")
            return
        print(f"\n{'ID':<4} {'Prodavac':<20} {'Datum':<22} {'Iznos'}")
        print("-" * 56)
        for r in receipts:
            print(f"{r.id:<4} {r.seller_name:<20} {r.timestamp.strftime('%Y-%m-%d %H:%M:%S'):<22} {r.total:.2f}")

    # ---- Seller ----

    def _seller_menu(self, user: User) -> None:
        while True:
            print("\n--- Meni prodavca ---")
            print("1. Pregledaj dostupne ljubimce")
            print("2. Prodaj ljubimca")
            print("0. Odjavi se")
            choice = input("Izbor: ").strip()

            if choice == "1":
                self._list_available_pets()
            elif choice == "2":
                self._sell_pet(user)
            elif choice == "0":
                print("Odjavljeni ste.")
                break
            else:
                print("Nevazeci izbor.")

    def _list_available_pets(self) -> None:
        pets = self._pet_service.get_available()
        if not pets:
            print("Nema dostupnih ljubimaca.")
            return
        print(f"\n{'ID':<4} {'Ime':<12} {'Latinski':<28} {'Tip':<10} {'Cena'}")
        print("-" * 64)
        for p in pets:
            print(f"{p.id:<4} {p.name:<12} {p.latin_name:<28} {p.type.value:<10} {p.price:.2f}")

    def _sell_pet(self, user: User) -> None:
        self._list_available_pets()
        try:
            pet_id = int(input("\nUnesite ID ljubimca za prodaju: ").strip())
            receipt = self._sales_service.sell(pet_id, user.full_name)
            print(f"\nProdaja uspesna!")
            print(f"Fiskalni racun #{receipt.id}")
            print(f"  Prodavac: {receipt.seller_name}")
            print(f"  Datum: {receipt.timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"  Ukupan iznos: {receipt.total:.2f}")
        except ValueError as e:
            print(f"Greska: {e}")
