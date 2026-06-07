[Español](README.es.md) | [English](README.en.md)

---

# QuickServeCLI (`qserve`)

Servidor HTTP instantaneo de cero configuracion para el terminal.

`qserve` convierte cualquier directorio en un servidor web en segundos, con autenticacion CLI, seleccion automatica de puerto y tunel publico opcional.

## Por que usarlo

Evita recordar comandos largos como `python -m http.server`, resolver conflictos de puerto o configurar herramientas pesadas. Un alias, cero configuracion y listo.

## Caracteristicas

- Arranque muy rapido.
- Puertos inteligentes con deteccion de conflictos.
- Acceso publico opcional mediante `ngrok`.
- Codigo QR para pruebas en movil.
- Salida limpia e informativa.

## Instalacion

### Linux / macOS

```bash
./scripts/init.sh
```

### Windows PowerShell

```powershell
./scripts/init.ps1
```

## Uso

```bash
qserve
qserve ./dist
qserve --port 8080
qserve --port auto
qserve --qr
qserve --public --qr
```

## Acceso publico

La opcion `--public` usa `ngrok` cuando esta disponible. Es util para demos, pruebas desde movil o compartir temporalmente un directorio.

## Casos de uso

- Probar archivos estaticos.
- Compartir una build local.
- Revisar una pagina desde otro dispositivo.
- Crear un servidor temporal sin configurar un framework.
