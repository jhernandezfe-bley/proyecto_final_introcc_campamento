IA utilizada: Gemini



| Qué le pedí | Qué me respondió | Cómo comprobé que era correcto |

| --- | --- | --- |

| Que me explicara cómo sincronizar el fork del equipo con el repositorio del profesor y subir cambios con Git. | Que un fork no se actualiza solo, por lo que debía usar `git remote add curso`, `git pull --no-edit curso main` y `git push origin main` desde la carpeta del proyecto. | Ejecutando el código y los comandos de Git en la terminal y viendo que no salgan errores (`git remote -v`, `git pull --no-edit curso main` y `git push origin main` terminaron sin mensajes de error). |

| Que me ayudara a completar y dar coherencia al informe `equipo/INFORME.md` para el mundo `campamento`. | Que organizara las cinco secciones del informe, unificara la coherencia de las reglas y podas en el nivel 3 y redactara el error real de red y renombrado del árbol. | Ejecutando el código de revisión (`python3 semana4/revisar\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\_entrega.py campamento`) y comprobando que no salgan errores ni `FALTA` sobre `equipo/INFORME.md`. |

| Que revisara cómo dejar bien enlazada y registrada la imagen del árbol (`arbol\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\_nivel1.jpg`) tras moverla y renombrarla. | Que usara la ruta relativa `arbol\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\_nivel1.jpg` desde `equipo/INFORME.md` y registrara el cambio en Git para evitar archivos huérfanos. | Ejecutando el código y los comandos de Git/revisión y verificando que no salgan errores ni archivos sin registrar en `equipo/`. |

| Que me indicara qué sigue en la guía después del informe (Paso 11 y siguientes de la Parte B). | Que el siguiente paso es crear las bitácoras `equipo/ia\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\_NOMBRE.md` con tabla de tres columnas y al menos cinco filas, y luego correr la revisión, subir y ensayar. | Ejecutando el código (`python3 semana4/revisar\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\_entrega.py campamento`) tras crear el archivo y revisando que no salgan errores. |

| Que me ayudara a revisar el formato de la tabla de la bitácora y cómo indicar qué IA utilicé. | Que mantuviera la tabla de tres columnas con al menos cinco filas y pusiera el nombre de la IA arriba de la tabla sin romper el formato Markdown. | Ejecutando el código y revisando que el archivo `.md` no salgan errores y que la tabla se vea limpia al abrirla. |

