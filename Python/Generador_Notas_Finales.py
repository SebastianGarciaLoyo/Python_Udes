

def main():
    # Solicitar al usuario los estudiantes
    num_estudiantes = int(input("Ingrese el número de estudiantes del curso: "))
    
    # Creando variables para las notas y sumas
    suma_total_notas = 0.0
    promedio_maximo = 0.0
    promedio_minimo = 100.0 
    contador_reprobados = 0
    
    # Validar que haya al menos un estudiante
    if num_estudiantes <= 0:
        print("El número de estudiantes debe ser mayor a cero.")
        return
    
    # Definir porcentajes de cada corte
    porcentaje_corte1 = 0.30
    porcentaje_corte2 = 0.30
    porcentaje_corte3 = 0.40
    
    
    estudiante_actual = 1
    
    
    while estudiante_actual <= num_estudiantes:
        print(f"\n--- Estudiante {estudiante_actual} ---")
        
        # Validad las notas
        try:
            # Nota del primer corte
            nota1 = float(input("Ingrese la nota del primer corte (0-5.0): "))
            if nota1 < 0 or nota1 > 5.0:
                print("La nota debe estar entre 0 y 5.0. Intente nuevamente.")
                continue
            
            # Nota del segundo corte
            nota2 = float(input("Ingrese la nota del segundo corte (0-5.0): "))
            if nota2 < 0 or nota2 > 5.0:
                print("La nota debe estar entre 0 y 5.0. Intente nuevamente.")
                continue
            
            # Nota del tercer corte
            nota3 = float(input("Ingrese la nota del tercer corte (0-5.0): "))
            if nota3 < 0 or nota3 > 5.0:
                print("La nota debe estar entre 0 y 5.0. Intente nuevamente.")
                continue
                
        except ValueError:
            print("Por favor ingrese un valor numérico válido.")
            continue
        
        # Calcular la nota final ponderada del estudiante
        nota_final = (nota1 * porcentaje_corte1) + (nota2 * porcentaje_corte2) + (nota3 * porcentaje_corte3)
        
        # Acumular para el promedio total del curso
        suma_total_notas += nota_final
        
        # Actualizar promedio máximo si es necesario
        if nota_final > promedio_maximo:
            promedio_maximo = nota_final
        
        # Actualizar promedio mínimo si es necesario
        if nota_final < promedio_minimo:
            promedio_minimo = nota_final
        
        # Contar estudiantes reprobados
        if nota_final < 3.0:
            contador_reprobados += 1
        
        # Incrementar contador de estudiantes procesados
        estudiante_actual += 1
    
    # Calcular el promedio final del curso
    promedio_curso = suma_total_notas / num_estudiantes
    
    # Mostrar los resultados
    print("\n" + "="*50)
    print("RESULTADOS DEL CURSO")
    print("="*50)
    print(f"1. Promedio de la nota final del curso: {promedio_curso:.2f}")
    print(f"2. Promedio más alto del curso: {promedio_maximo:.2f}")
    print(f"3. Promedio más bajo del curso: {promedio_minimo:.2f}")
    print(f"4. Número de personas que no aprobaron: {contador_reprobados}")
    print("="*50)


if __name__ == "__main__":
    main()