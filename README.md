# Компьютерное зрение

[ЛР1 Камера и калибровка](notebooks/lab01_camera.ipynb)  
[ЛР2 Фильтры и измерение](notebooks/lab02_filters.ipynb)  
[ЛР3 Сопоставление точек и видео](notebooks/lab03_classical.ipynb)  
[ЛР4 Спутниковые снимки EuroSAT](notebooks/lab04_dataset.ipynb)  
[ЛР5 Классификация с помощью SVM](notebooks/lab05_svm.ipynb)  
[ЛР6 Сравнение CNN и SVM](notebooks/lab06_cnn.ipynb)

## Классификация спутниковых снимков

В каждом из четырёх классов по 300 снимков Sentinel-2  
Снимки одного квадрата 25 × 25 км входят только в одну выборку

![Пашня лес застройка и вода](reports/eurosat/classes.png)

| Метод | Верно из 200 | Accuracy | Macro F1 |
|---|---:|---:|---:|
| Постоянный ответ | 50 | 25% | 0.100 |
| SVM на цвете и HOG | 196 | 98% | 0.980 |
| CNN | 177 | 88.5% | 0.883 |

SVM ошибся на трёх снимках пашни и одном снимке воды  
CNN приняла воду за лес 11 раз  

[Паспорт данных](datasheet.md)  
[Разбиение](data/split.csv)  
[Кривые обучения](reports/eurosat/curves.png)  
[Матрицы ошибок](reports/eurosat/comparison.png)  
[Прогнозы SVM](reports/eurosat/svm.csv)  
[Прогнозы CNN](reports/eurosat/cnn.csv)

## Запуск

Из корня проекта на Python 3.12

```bash
uv run --locked python -m jupyterlab
```

