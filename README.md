Bitácora de mi ruta: Linux → Redes (CCNA) → Cloud → Ciberseguridad
## Comandos

ssh usuario@servidor -p puerto   → conectarse a otra máquina por terminal (-p = puerto)
exit                             → cerrar la sesión y salir del servidor
ls                               → ver los archivos de la carpeta actual
la                               → como ls, pero muestra también archivos ocultos (los que empiezan con .)
cat archivo                      → mostrar el contenido de un archivo
cd carpeta                       → entrar a una carpeta
cd -                             → volver a la carpeta donde estabas antes
Ctrl+C                           → cancelar un comando que se quedó esperando
Tab                              → autocompletar nombres de archivos y comandos

## Símbolos de rutas

/          → la raíz del sistema (el inicio de todo)
.          → la carpeta actual
..         → la carpeta de arriba (la carpeta "padre")
~          → tu carpeta personal (/home/tu_usuario)
./archivo  → ruta relativa: "archivo, aquí donde estoy"
/home/bandit1/archivo → ruta absoluta: la dirección completa desde la raíz

## Trucos

archivos con nombre "-"      → usar ./- o ruta absoluta, porque "-" solo lo toman como opción
--                           → "aquí terminan las opciones": cat -- -  lee el archivo "-"
archivos que empiezan con .  → están ocultos; ls no los muestra, la (o ls -a) sí