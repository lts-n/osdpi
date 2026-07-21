# osdpi

**osdpi** (OSD Package Installer) es el gestor de paquetes oficial de **OSD** (Open Software Distribution).

## Características

- **Instalación de paquetes**: Descarga e instala paquetes `.deb` desde el repositorio oficial de OSD
- **Eliminación de paquetes**: Desinstala paquetes previamente instalados
- **Gestión de archivos temporales**: Limpia archivos de descarga temporales
- **Verificación de versión**: Muestra la versión actual del gestor

## Requisitos

- Python 3
- `wget` (para descargar paquetes)
- `dpkg` (para gestionar paquetes `.deb`)
- Linux (preferiblemente OSD) 

## Instalación

```bash
git clone https://github.com/lts-n/osdpi.git
cd osdpi
chmod +x usr/bin/osdpi
```

Para instalar globalmente:

```bash
sudo cp -r usr/* /usr/
```

## Uso

```bash
osdpi <comando> [paquete]
```

### Comandos disponibles

| Comando | Descripción |
|---------|-------------|
| `install <paquete>` | Descarga e instala un paquete `.deb` |
| `remove <paquete>` | Elimina un paquete instalado |
| `version` | Muestra la versión de osdpi |
| `cleanup` | Limpia archivos temporales de descarga |

### Ejemplos

```bash
# Instalar un paquete
osdpi install neofetch

# Eliminar un paquete
osdpi remove neofetch

# Ver versión
osdpi version

# Limpiar archivos temporales
osdpi cleanup
```

## Estructura del proyecto

```
osdpi/
├── README.md
├── usr/
│   ├── bin/
│   │   └── osdpi          # Punto de entrada principal
│   └── lib/
│       └── osdpi/
│           ├── __init__.py
│           ├── Command.py  # Sistema de registro de comandos
│           ├── commands.py # Implementación de comandos
│           ├── servers.py  # Configuración de repositorios
│           └── Version.py  # Información de versión
└── .gitignore
```

## Repositorio de paquetes

osdpi se conecta al repositorio oficial de OSD, alojado en GitHub Pages:

```
https://lts-n.github.io/osd-repo/
```

La configuración del repositorio se encuentra en `usr/lib/osdpi/servers.py`.

## Desarrollo

- **Command.py**: Sistema de registro que permite agregar nuevos comandos fácilmente
- **commands.py**: Implementación de la lógica de cada comando
- **servers.py**: Configuración del servidor de repositorio
- **Version.py**: Gestión de número de versión

### Agregar un nuevo comando

1. Agrega la función en `commands.py`
2. Registra el comando en `Command.py` usando `Command("nombre", funcion)`

## Acerca de OSD

OSD (Open Software Distribution) es una distribución GNU/Linux basada en Ubuntu cuyas características principales son:

 - La eliminación de apt y su sustitución por osdpi.
 - La progresiva eliminación de la dependencia de dpkg.
 - Una estructura de paquetes más cercana a BSD.
 - El hecho de que el sistema base no está hecho por paquetes.
 - El hecho de que los repositorios osdpi son más fáciles de mantener que los repositorios apt.
 - El hecho de que OSD, aunque usa paquetes .deb los estrucutura de una forma diferente para tener una estructura de paquetes más parecida a FreeBSD.

## Licencia

Este proyecto está licenciado bajo la GNU General Public License v3.0. Consulta el archivo [LICENSE](LICENSE) para más detalles.