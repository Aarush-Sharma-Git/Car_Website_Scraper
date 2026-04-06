from openpyxl import Workbook


# Excel file
def export_to_excel(listings, filename="results.xlsx"):


    wb = Workbook()
    ws = wb.active
    ws.title = "Car Listings"

    # Add column headers
    ws.append(["Title", "Price", "Mileage"])

    for car in listings:
        ws.append([car["Title"], car["Price"], car["Mileage"]])

    wb.save(filename)

    return filename