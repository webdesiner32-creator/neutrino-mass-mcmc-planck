import os
from getdist.mcsamples import loadMCSamples
import getdist.plots as gdplt
import matplotlib.pyplot as plt

# Указываем ПРАВИЛЬНЫЙ путь к папке и корню файлов
# Если файлы лежат в папке chains и называются final_scientific_result.1.txt...
file_root = 'chains/final_scientific_result'

if not os.path.exists(f"{file_root}.1.txt"):
    print(f"❌ Файл {file_root}.1.txt не найден! Проверь название в папке chains.")
else:
    try:
        # ignore_rows=0.3 отсекает первые 30% шагов (burn-in), когда алгоритм еще "тупил"
        samples = loadMCSamples(file_root, settings={'ignore_rows': 0.3})
        
        # Получаем красивые названия параметров для графика
        # Если в конфиге не было меток, mnu может быть под индексом или именем 'mnu'
        
        g = gdplt.get_subplot_plotter(width_inch=10)
        
        # Строим "треугольник" для массы нейтрино и Хаббла
        # 'mnu' и 'H0' - это стандартные имена параметров в Cobaya
        g.triangle_plot(samples, ['mnu', 'H0'], filled=True, title_limit=True)
        
        plt.savefig('THE_ANSWER.png', dpi=300)
        print("\n✅ УСПЕХ! График сохранен как THE_ANSWER.png")
        
        # Вывод статистики в терминал
        print("\n" + "="*40)
        print("ФИНАЛЬНЫЕ НАУЧНЫЕ ДАННЫЕ:")
        print(samples.getInlineLatex('mnu', limit=1)) # 1 = 68% confidence interval
        print(samples.getInlineLatex('H0', limit=1))
        print("="*40)

    except Exception as e:
        print(f"❌ Ошибка анализа: {e}")
        print("Попробуй посмотреть список доступных параметров:")
        if 'samples' in locals():
            print(samples.paramNames.list())