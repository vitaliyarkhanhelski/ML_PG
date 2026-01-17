## Informacje organizacyjne
- Zaliczenie projektowe w maju.
- Na zaliczenie liczy się kod i materiały z zajęć.
- Projekt: własny zbiór danych (nie z udostępnionego repozytorium uczelnianego).
- Kod wyjaśniamy, nie uruchamiamy na zajęciach.
- Warto jak najszybciej zacząć pracę nad projektem.

## Projekty — główne kroki
1. **Pobranie danych**: wybór i pobranie datasetu (np. Kaggle, przez API).
2. **Przygotowanie danych**: czyszczenie, braki, poprawne typy.
3. **Feature engineering**: tworzenie nowych cech.
4. **Modelowanie**: np. regresja liniowa, logistyczna.
5. **Optymalizacja i interpretacja**:
   - strojenie hiperparametrów (np. Optuna),
   - interpretacja wyników (feature importance, SHAP, PDP).

Punktacja: każdy krok 0–2 pkt, maks 10; dodatkowe punkty za jakość kodu i dobre praktyki (np. konfiguracja w `.env`).

## Rodzaje uczenia maszynowego
- **Supervised Learning**: mamy dane X i target Y, przewidujemy Y.
  - **Regresja**: Y jest ciągłe (np. cena, sprzedaż).
  - **Klasyfikacja**: Y to klasy (np. kupił/nie kupił).
- **Unsupervised Learning**: brak targetu Y, szukamy wzorców.
- **Reinforcement Learning**: agent uczy się przez nagrody i kary.

## Najważniejsze pojęcia
- **Target (Y)**: to, co chcemy przewidzieć.
- **Data leakage**: używanie informacji, której nie mamy w momencie predykcji.
- **Benchmark**: prosty model bazowy do porównania postępów.
- **POC (Proof of Concept)**: wstępne potwierdzenie, że pomysł ma sens.
- **MVP**: minimalna działająca wersja produktu po POC.

## Przygotowanie danych — co jest ważne
- Sprawdzenie braków, błędów, typów danych.
- Zrozumienie rozkładu danych (np. histogram).
- Tworzenie nowych zmiennych, usuwanie szumu.
- Czasem warto użyć mniejszej próbki do wstępnej analizy.

## Regresja liniowa — intuicja
- Szukamy prostej, która minimalizuje sumę kwadratów błędów.
- Wzór: `y = ax + b`.
- Nie każdy problem da się opisać linią — czasem potrzebne są krzywe.

## PCA (redukcja wymiarów)
- Łączy skorelowane zmienne w nowe, prostsze cechy.
- Zmniejsza liczbę wymiarów, ale traci się interpretowalność.
- Nie stosuj PCA, jeśli interpretacja cech jest kluczowa.

## Trendy / tematy poboczne (krótko)
- GenAI, RAG, Multi‑Agent Systems — warto obserwować.
- Rynek zmienia się szybko, ważny jest ciągły rozwój.
