import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Permisos (Sheets completo)
SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

# Rutas absolutas (MUY IMPORTANTE para Flet)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CREDENTIALS_PATH = os.path.join(BASE_DIR, "credentials.json")
TOKEN_PATH = os.path.join(BASE_DIR, "token.json")


def get_service():
    creds = None

    # 1️⃣ Si existe token.json → usar sesión guardada
    if os.path.exists(TOKEN_PATH):
        creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)

    # 2️⃣ Si no hay credenciales o no son válidas
    if not creds or not creds.valid:
        # 3️⃣ Si el token expiró pero se puede refrescar → automático
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # 4️⃣ Primera vez → abrir navegador y pedir permisos
            if not os.path.exists(CREDENTIALS_PATH):
                raise FileNotFoundError(
                    "No existe credentials.json. "
                    "Debes descargarlo desde Google Cloud Console."
                )

            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_PATH, SCOPES)

            # Abre navegador del sistema
            creds = flow.run_local_server(port=0)

        # 5️⃣ Guardar token para futuras ejecuciones
        with open(TOKEN_PATH, "w", encoding="utf-8") as token:
            token.write(creds.to_json())

    # 6️⃣ Crear y devolver el servicio de Google Sheets
    service = build("sheets", "v4", credentials=creds)
    return service
