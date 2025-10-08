class Wezel:
    def __init__(self, wartosc, wskaznik=None):
        self._wartosc = wartosc
        self._wskaznik = wskaznik

    @property
    def wartosc(self):
        return self._wartosc

    @wartosc.setter
    def wartosc(self, wartosc):
        if not wartosc:
            raise ValueError("Wartość węzła nie może być pusta")
        self._wartosc = wartosc

    @property
    def wskaznik(self):
        return self._wskaznik

    @wskaznik.setter
    def wskaznik(self, wartosc):
        self._wskaznik = wartosc


class ListaJednokierunkowa:
    def __init__(self, head=None, tail=None):
        self._head = head
        self._tail = tail

    def dodaj_na_poczatku(self, element):
        element.wskaznik = self._head
        self._head = element
        if self._tail is None:
            self._tail = element

    def dodaj_na_koncu(self, element):
        if self._tail is None:
            self._head = self._tail = element
        else:
            self._tail.wskaznik = element
            self._tail = element

    def usun_z_poczatku(self):
        if self._head is not None:
            self._head = self._head.wskaznik
            if self._head is None:
                self._tail = None

    def usun_z_konca(self):
        if self._head is None:
            return

        if self._head.wskaznik is None:
            # tylko jeden element w liście
            self._head = None
            self._tail = None
            return

        element = self._head
        while element.wskaznik.wskaznik is not None:
            element = element.wskaznik

        element.wskaznik = None
        self._tail = element

    def znajdz(self, szukana):
        element = self._head
        while element is not None:
            if element.wartosc == szukana:
                return "TAK"
            element = element.wskaznik
        return "NIE"

    def dlugosc(self):
        i = 0
        element = self._head
        while element is not None:
            i += 1
            element = element.wskaznik
        return i

    def usun(self, element):
        if self._head is None:
            return f"Nie znaleziono elementu {element} na liście - nie można usunąć"
        el = self._head
        if (el.wartosc == element):
            self._head = el.wskaznik
            return f"Usunięto element {element}"
        while el.wskaznik is not None:
            poprzedni = el
            el = el.wskaznik
            if el.wartosc == element:
                poprzedni.wskaznik = el.wskaznik
                return f"Usunięto element {element}"
        return f"Nie znaleziono elementu {element} na liście - nie można usunąć"

    def usun_wszystkie(self, element):
        while self.znajdz(element) == "TAK":
            self.usun(element)

    def wyswietl(self):
        element = self._head
        while element is not None:
            print(element.wartosc, end=", ")
            element = element.wskaznik
        print()


class Wezel2:
    def __init__(self, wartosc, wskaznik_nas=None, wskaznik_pop=None):
        self._wartosc = wartosc
        self._wskaznik_nas = wskaznik_nas
        self._wskaznik_pop = wskaznik_pop

    @property
    def wartosc(self):
        return self._wartosc

    @wartosc.setter
    def wartosc(self, wartosc):
        if not wartosc:
            raise ValueError("Wartość węzła nie może być pusta")
        self._wartosc = wartosc

    @property
    def wskaznik_nas(self):
        return self._wskaznik_nas

    @wskaznik_nas.setter
    def wskaznik_nas(self, wartosc):
        self._wskaznik_nas = wartosc

    @property
    def wskaznik_pop(self):
        return self._wskaznik_pop

    @wskaznik_pop.setter
    def wskaznik_pop(self, wartosc):
        self._wskaznik_pop = wartosc


class ListaDwukierunkowa:
    def __init__(self, head=None, tail=None):
        self._head = head
        self._tail = tail

    def dodajNaPoczatku(self, element):
        element.wskaznik_nas = self._head
        if self._head is not None:
            self._head.wskaznik_pop = element
        self._head = element
        if self._tail is None:
            self._tail = element

    def dodajNaKoncu(self, element):
        if self._tail is None:
            self._head = self._tail = element
        else:
            self._tail.wskaznik_nas = element
            element.wskaznik_pop = self._tail
            self._tail = element

    def usunZPoczatku(self):
        if self._head is not None:
            self._head = self._head.wskaznik_nas
            if self._head is not None:
                self._head.wskaznik_pop = None
            else:
                self._tail = None

    def usunZKonca(self):
        if self._tail is None:
            return
        if self._tail.wskaznik_pop is None:
            # jeden element
            self._head = None
            self._tail = None
        else:
            self._tail = self._tail.wskaznik_pop
            self._tail.wskaznik_nas = None

    def znajdz(self, szukana):
        element = self._head
        while element is not None:
            if element.wartosc == szukana:
                return "TAK"
            element = element.wskaznik_nas
        return "NIE"

    def dlugosc(self):
        i = 0
        element = self._head
        while element is not None:
            i += 1
            element = element.wskaznik_nas
        return i

    def usun(self, element):
        if self._head is None:
            return f"Nie znaleziono elementu {element} na liście - nie można usunąć"
        el = self._head
        if (el.wartosc == element):
            self._head = el.wskaznik_nas
            self._head.wskaznik_pop = None
            return f"Usunięto element {element}"
        while el.wskaznik_nas is not None:
            el = el.wskaznik_nas
            if el.wartosc == element:
                if el.wskaznik_pop is not None:
                    el.wskaznik_pop.wskaznik_nas = el.wskaznik_nas
                if el.wskaznik_nas is not None:
                    el.wskaznik_nas.wskaznik_pop = el.wskaznik_pop
                return f"Usunięto element {element}"
        return f"Nie znaleziono elementu {element} na liście - nie można usunąć"

    def usunWszystkie(self, element):
        while self.znajdz(element) == "TAK":
            self.usun(element)

    def wyswietlOdPoczatku(self):
        element = self._head
        while element is not None:
            print(element.wartosc, end=", ")
            element = element.wskaznik_nas
        print()

    def wyswietlOdKonca(self):
        element = self._tail
        while element is not None:
            print(element.wartosc, end=", ")
            element = element.wskaznik_pop
        print()


if __name__ == "__main__":
    lista1 = ListaJednokierunkowa()

    lista1.dodaj_na_poczatku(Wezel(10))
    lista1.dodaj_na_poczatku(Wezel(5))

    lista1.dodaj_na_koncu(Wezel(15))
    lista1.dodaj_na_koncu(Wezel(20))

    print("\n---------JEDNOKIERUNKOWA------------")
    lista1.wyswietl()
    print(f"Długość listy 1: {lista1.dlugosc()}")
    print(f"Czy na liście 1 istnieje wartość 20? ODPOWIEDŹ: {lista1.znajdz(20)}")
    print(lista1.usun(30))

    print("Lista 1 po usunięciu z początku:")
    lista1.usun_z_poczatku()
    lista1.wyswietl()
    print(f"Długość listy 1: {lista1.dlugosc()}")
    print(f"Czy na liście 1 istnieje wartość 20? ODPOWIEDŹ: {lista1.znajdz(20)}")
    print(lista1.usun(10))

    print("Lista 1 po usunięciu z końca:")
    lista1.usun_z_konca()
    lista1.wyswietl()
    print(f"Długość listy 1: {lista1.dlugosc()}")
    print(f"Czy na liście 1 istnieje wartość 20? ODPOWIEDŹ: {lista1.znajdz(20)}")
    print("\nUsuwanie wszystkich wystąpień:")
    lista1.dodaj_na_poczatku(Wezel(12))
    lista1.dodaj_na_koncu(Wezel(13))
    lista1.dodaj_na_koncu(Wezel(12))
    lista1.wyswietl()
    lista1.usun_wszystkie(12)
    lista1.wyswietl()

    print("\n----------DWUKIERUNKOWA-------------")

    lista2 = ListaDwukierunkowa()

    lista2.dodajNaPoczatku(Wezel2("A"))
    lista2.dodajNaKoncu(Wezel2("B"))
    lista2.dodajNaKoncu(Wezel2("C"))
    lista2.dodajNaPoczatku(Wezel2("START"))

    lista2.wyswietlOdPoczatku()
    lista2.wyswietlOdKonca()
    print(f"Długość listy 2: {lista2.dlugosc()}")
    print(f"Czy na liście 2 istnieje wartość START? ODPOWIEDŹ: {lista2.znajdz('START')}")
    print(lista2.usun("STOP"))

    lista2.usunZPoczatku()
    lista2.wyswietlOdPoczatku()
    print(f"Długość listy 2: {lista2.dlugosc()}")
    print(f"Czy na liście 2 istnieje wartość START? ODPOWIEDŹ: {lista2.znajdz('START')}")
    print(lista2.usun("A"))

    lista2.usunZKonca()
    lista2.wyswietlOdPoczatku()
    print(f"Długość listy 2: {lista2.dlugosc()}")
    print(f"Czy na liście 2 istnieje wartość START? ODPOWIEDŹ: {lista2.znajdz('START')}")
    print("\nUsuwanie wszystkich wystąpień:")
    lista2.dodajNaPoczatku(Wezel2("STOP"))
    lista2.dodajNaKoncu(Wezel2("START"))
    lista2.dodajNaKoncu(Wezel2("STOP"))
    lista2.wyswietlOdPoczatku()
    lista2.usunWszystkie("STOP")
    lista2.wyswietlOdPoczatku()
