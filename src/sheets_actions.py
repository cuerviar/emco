from google_service import get_service


def leer_sheet():
    service = get_service()
    sheet = service.spreadsheets()

    result = (
        sheet.values()
        .get(
            spreadsheetId="1MGDCsotwT1MSFrxIqf0MT81zEe-umQ41tDSBr3IlJx0",
            range="hoja1!A1:C3",
        )
        .execute()
    )

    return result.get("values", [])


def agregar_nueva_fila():
    service = get_service()
    sheet = service.spreadsheets()

    request = sheet.values().append(
        spreadsheetId="1MGDCsotwT1MSFrxIqf0MT81zEe-umQ41tDSBr3IlJx0",
        range="hoja1!A1",
        valueInputOption="USER_ENTERED",
        insertDataOption="INSERT_ROWS",
        body={"values": [["Juan", 25, "=5+5"]]},
    )

    response = request.execute()

    return response


def editar():
    service = get_service()
    sheet = service.spreadsheets()

    request = sheet.values().update(
        spreadsheetId="1MGDCsotwT1MSFrxIqf0MT81zEe-umQ41tDSBr3IlJx0",
        range="hoja1!C3",
        valueInputOption="USER_ENTERED",
        body={"values": [["EDITADO"]]},
    )

    response = request.execute()

    return response
