from google_service import get_service

service = get_service()
sheet = service.spreadsheets()

def leer():
    request = sheet.values().get(
        spreadsheetId="1MGDCsotwT1MSFrxIqf0MT81zEe-umQ41tDSBr3IlJx0",
        range="item!A:B",
    )

    response = request.execute()

    return response


def add(nombre):
    request = sheet.values().get(
        spreadsheetId="1MGDCsotwT1MSFrxIqf0MT81zEe-umQ41tDSBr3IlJx0",
        range="item!A:B",
    )

    response = request.execute()

    count = len(response.get("values", [])) - 1

    request = sheet.values().append(
        spreadsheetId="1MGDCsotwT1MSFrxIqf0MT81zEe-umQ41tDSBr3IlJx0",
        range="item!A1",
        valueInputOption="USER_ENTERED",
        insertDataOption="INSERT_ROWS",
        body={"values": [[count + 1, nombre]]},
    )

    response = request.execute()

    print(response)

    return response


def editar():
    request = sheet.values().update(
        spreadsheetId="1MGDCsotwT1MSFrxIqf0MT81zEe-umQ41tDSBr3IlJx0",
        range="hoja1!C3",
        valueInputOption="USER_ENTERED",
        body={"values": [["EDITADO"]]},
    )

    response = request.execute()

    return response
