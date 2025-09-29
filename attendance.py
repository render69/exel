import pandas as pd

# читаем файл
df = pd.read_excel("input.xlsx", skiprows=2)

# нормализация названий колонок
df.columns = df.columns.str.strip().str.replace(r"\s+", " ", regex=True).str.replace("\xa0", " ")

time_col = [c for c in df.columns if "Время" in c][0]
fio_col = [c for c in df.columns if "ФИО" in c][0]
event_col = [c for c in df.columns if "Событие" in c][0]
device_col = [c for c in df.columns if "Имя устройства" in c][0]

print("Используем колонки:", time_col, fio_col, event_col, device_col)

# список устройств
devices = sorted(df[device_col].dropna().unique())
print("\nДоступные устройства:")
for i, dev in enumerate(devices, 1):
    print(f"{i}. {dev}")
print("0. Все устройства")

choice = input("\nВведите номер устройства (или 0 для всех): ").strip()

if choice == "0":
    selected_df = df.copy()
    out_filename = "result_all.xlsx"
else:
    try:
        choice_num = int(choice)
        if 1 <= choice_num <= len(devices):
            device_name = devices[choice_num - 1]
            selected_df = df[df[device_col] == device_name].copy()
            # безопасное имя файла (без спецсимволов)
            safe_name = "".join(c for c in device_name if c.isalnum() or c in (" ", "_", "-")).strip()
            out_filename = f"result_{safe_name}.xlsx"
        else:
            raise ValueError
    except ValueError:
        print("Неверный выбор устройства!")
        exit()

# обработка
selected_df[time_col] = pd.to_datetime(selected_df[time_col], format="%d.%m.%Y %H:%M:%S", errors="coerce")

selected_df[event_col] = selected_df[event_col].replace({
    "Въезд с подтверждением": "Вход",
    "Выезд с подтверждением": "Выход"
})

selected_df = selected_df.sort_values([fio_col, time_col])

selected_df["prev_time"] = selected_df.groupby(fio_col)[time_col].shift()
selected_df["prev_action"] = selected_df.groupby(fio_col)[event_col].shift()

selected_df["длительность"] = selected_df.apply(
    lambda x: x[time_col] - x["prev_time"]
    if x[event_col] == "Выход" and x["prev_action"] == "Вход"
    else pd.Timedelta(0),
    axis=1
)

selected_df["date"] = selected_df[time_col].dt.date

daily = selected_df.groupby([fio_col, "date"])["длительность"].sum().reset_index()

pivot = daily.pivot(index=fio_col, columns="date", values="длительность").fillna(pd.Timedelta(0))

total = selected_df.groupby(fio_col)["длительность"].sum()
pivot["Итого"] = total

def format_timedelta(td):
    total_seconds = int(td.total_seconds())
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours}ч {minutes}м {seconds}с"

pivot = pivot.applymap(format_timedelta)

# сохраняем
pivot.to_excel(out_filename)

print(f"Готово! Результат сохранён в {out_filename}")
