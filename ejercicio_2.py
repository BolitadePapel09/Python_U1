asistencias = [
    ("Matemáticas", "Juan", "2024-09-01"),
    ("Matemáticas", "Ana", "2024-09-01"),
    ("Física", "Juan", "2024-09-01"),
    ("Matemáticas", "Juan", "2024-09-02"),
    ("Física", "Ana", "2024-09-02")
]

# Crear un diccionario donde cada asignatura tenga un conjunto de alumnos que asistieron.
asignaturas = {}

for materia, alumno, fecha in asistencias:
    if materia not in asignaturas:
        asignaturas[materia] = set()
    asignaturas[materia].add(alumno)

print(asignaturas)
#/// Calcular cuántos días distintos asistió cada alumno
asistencias_por_alumno = {}

for materia, alumno, fecha in asistencias:
    if alumno not in asistencias_por_alumno:
        asistencias_por_alumno[alumno] = set()
    asistencias_por_alumno[alumno].add(fecha)

dias_por_alumno = {}

for alumno, fechas in asistencias_por_alumno.items():
    dias_por_alumno[alumno] = len(fechas)

print(dias_por_alumno)

#/// Identificar al alumno con mayor número de asistencias totales.
conteo_asistencias = {}

for materia, alumno, fecha in asistencias:
    if alumno in conteo_asistencias:
        conteo_asistencias[alumno] += 1
    else:
        conteo_asistencias[alumno] = 1

alumno_mas_asistencias = max(
    conteo_asistencias,
    key=conteo_asistencias.get
)

print("Alumno con más asistencias:", alumno_mas_asistencias)

#///
