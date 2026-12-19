# 06 · Format gjeometrike në Python

## Diagrami i klasave

```mermaid
classDiagram
    class Shape {
        <<abstract>>
        +color: str
        +calculate_area()* float
        +calculate_perimeter()* float
    }
    class Rectangle {
        +width: float
        +height: float
        +calculate_area() float
        +calculate_perimeter() float
    }
    class Circle {
        +radius: float
        +calculate_area() float
        +calculate_perimeter() float
    }
    class Square {
        +side: float
    }
    Shape <|-- Rectangle
    Shape <|-- Circle
    Rectangle <|-- Square
```

## Çfarë është realizuar

- `Shape` është klasë abstrakte që ruan ngjyrën dhe përcakton metodat për sipërfaqen dhe perimetrin.
- `Rectangle` trashëgon nga `Shape` dhe llogarit sipërfaqen e perimetrin nga gjerësia dhe lartësia.
- `Circle` trashëgon nga `Shape` dhe llogarit sipërfaqen e perimetrin duke përdorur rrezen dhe π.
- `Square` trashëgon nga `Rectangle` dhe përdor brinjën si gjerësi dhe lartësi.
- Dimensionet kontrollohen që të jenë pozitive. `main.py` krijon format, i ruan në listë dhe shfaq ngjyrën, sipërfaqen dhe perimetrin.

Klasat janë në skedarë të ndarë brenda `Python`: `shape.py`, `rectangle.py`, `circle.py` dhe `square.py`.

## Ekzekutimi

Hapni terminalin në dosjen `Week-03/06-ushtrimiMeDiagrame/Python` dhe ekzekutoni:

```powershell
python main.py
```
