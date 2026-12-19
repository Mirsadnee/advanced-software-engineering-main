# RAPORT – ISP në Python

## Ndryshimet

- Ndërfaqet janë ndarë në skedarë të veçantë: `Python/booking_portal.py` përcakton `BookingPortal` me metodën `reserve()`, kurse `Python/admin_portal.py` përcakton `AdminPortal` me metodat `add_seats()` dhe `count()`.
- `StudentOnly` zbaton vetëm `BookingPortal`; nuk ka më metoda administrative që hedhin `NotImplementedError`.
- `ReservationService` zbaton `BookingPortal` dhe `AdminPortal`, sepse ofron funksionet për studentin dhe administratorin.
- `main.py` tipizon secilin ekran sipas ndërfaqes përkatëse. Ekrani administrativ kontrollon `AdminPortal` dhe trajton rastin kur merr `StudentOnly`.

## Arsyetimi për ISP

ISP (Interface Segregation Principle) thotë që një klasë nuk duhet të detyrohet të zbatojë metoda që nuk i përdor. Ndarja në `BookingPortal` dhe `AdminPortal` bën që `StudentOnly` të zbatojë vetëm veprimin e rezervimit. `ReservationService` i zbaton të dyja ndërfaqet, ndaj mund të përdoret nga të dy ekranet.

## Verifikimi

U ekzekutua `python main.py` nga `Week-03/05-ISP/Python`:

```text
Student1 CONFIRMED Student2 FULL [9000]
Rezervime 1, vende 2
StudentOnly nuk zbaton AdminPortal; ekrani administrativ nuk mund ta përdorë
```

Student1 u konfirmua dhe pagoi 9 000 centë; Student2 mori `FULL`. Shërbimi raportoi një rezervim dhe shtoi dy vende. Ekrani i studentit mori `TEST` nga `StudentOnly`; ekrani administrativ e refuzoi atë sepse zbaton vetëm `BookingPortal`.
