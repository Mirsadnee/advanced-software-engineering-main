# RAPORT – LSP në Python

Komanda u ekzekutua nga `Week-03/03-LSP/Python`:

```powershell
python main.py
```

## Dalja para korrigjimit

```text
Student1 CONFIRMED Student2 FULL [9000]
Card 9000 True True OK
Card 1 True True OK
Card 99 True True OK
Card 100 True True OK
Card 0 False False OK
Card -1 False False OK
Voucher 9000 True True OK
Voucher 1 True False SHKELJE
Voucher 99 True False SHKELJE
Voucher 100 True True OK
Voucher 0 False False OK
Voucher -1 False False OK
Shkelje në rastet e provuara 2
Student2 DECLINED vende 1 rezervime 0 SMS 0
AssertionError: Kontrata e pagesës
```

## Dalja pas korrigjimit

```text
Student1 CONFIRMED Student2 FULL [9000]
Card 9000 True True OK
Card 1 True True OK
Card 99 True True OK
Card 100 True True OK
Card 0 False False OK
Card -1 False False OK
Voucher 9000 True True OK
Voucher 1 True True OK
Voucher 99 True True OK
Voucher 100 True True OK
Voucher 0 False False OK
Voucher -1 False False OK
Shkelje në rastet e provuara 0
Student2 CONFIRMED vende 0 rezervime 1 SMS 1
```

## Arsyetimi për LSP

Kontrata e pagesës kërkon të pranohet çdo shumë pozitive në centë dhe të refuzohen zeroja e vlerat negative. `Card` e zbatonte këtë rregull, por `Voucher` pranonte vetëm shuma prej të paktën 100 centësh. Kështu, `Voucher` refuzonte gabimisht 1 dhe 99 centë dhe nuk mund ta zëvendësonte `Card` sipas pritshmërisë së `ReservationService`. Kushti u ndryshua në `cents > 0`. Pas korrigjimit kuponi konfirmon rezervimin, vendi ruhet dhe dërgohet SMS.

## Rast kufitar

`charge(0)` duhet të kthejë `False`, ndërsa `charge(1)` duhet të kthejë `True` për të dyja mënyrat e pagesës. Dalja pas korrigjimit i konfirmon këto rezultate.
