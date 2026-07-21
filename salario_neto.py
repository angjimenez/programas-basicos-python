salario_bruto = float(input("ingresa el salario bruto: "))
impuestos = float (input("ingresa el porcentaje de impuestos: "))
deducciones = float(input("ingresa las deducciones: "))

descuento_impuestos = salario_bruto * (impuestos / 100)

salario_neto = salario_bruto - descuento_impuestos - deducciones 

print("el salario neto es:", salario_neto)

