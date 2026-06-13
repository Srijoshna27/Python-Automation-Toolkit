from data_utils.excel_processor import ExcelProcessor

excel = ExcelProcessor(
    "employees.xlsx"
)

data = excel.load_excel()

print("Original Data")
print(data)

print("\nSummary")
print(
    excel.get_summary()
)

excel.save_excel(
    "employees_output.xlsx"
)