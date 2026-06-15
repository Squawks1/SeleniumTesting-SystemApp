from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time



# Configuración navegador


options = Options()

# options.add_argument("--headless")


driver = webdriver.Chrome(options=options)

URL = "http://127.0.0.1:5500/interfaz/login.html"


# Función login

def iniciar_sesion():

    driver.get(URL)

    time.sleep(2)

    usuario = driver.find_element(
        By.ID,
        "usuario"
    )

    password = driver.find_element(
        By.ID,
        "password"
    )


    usuario.send_keys("admin")

    password.send_keys("1234")


    driver.find_element(
        By.ID,
        "btnIngresar"
    ).click()


    time.sleep(2)


# Prueba correcto

def prueba_login():

    iniciar_sesion()


    assert "Inventario" in driver.title


    print(
        "Caso 1: Login correcto"
    )

# Prueba registro

def prueba_registro_producto():


    iniciar_sesion()


    driver.find_element(
        By.ID,
        "codigo"
    ).send_keys("P001")


    driver.find_element(
        By.ID,
        "nombre"
    ).send_keys("Mouse")


    driver.find_element(
        By.ID,
        "categoria"
    ).send_keys("Tecnologia")


    driver.find_element(
        By.ID,
        "precio"
    ).send_keys("15000")


    driver.find_element(
        By.ID,
        "stock"
    ).send_keys("10")

    driver.find_element(
        By.ID,
        "guardar"
    ).click()

    time.sleep(1)


    mensaje = driver.find_element(
        By.ID,
        "resultado"
    ).text

    #print(mensaje)

    assert "registrado" in mensaje.lower()

    print(
        "Caso 2: Registro correcto"
    )


# Prueba validacion precio

def prueba_precio_invalido():

    iniciar_sesion()

    driver.find_element(
        By.ID,
        "precio"
    ).send_keys("1500.50")

    driver.find_element(
        By.ID,
        "guardar"
    ).click()

    mensaje = driver.find_element(
        By.ID,
        "resultado"
    ).text

    #print(mensaje)

    assert "Precio debe ser entero" in mensaje

    print(
        "Caso 3: Validacion correcta"
    )

# Prueba consulta inventario

def prueba_consulta_inventario():

    iniciar_sesion()

    buscar = driver.find_element(
        By.ID,
        "buscar"
    )

    buscar.send_keys("P001")

    driver.find_element(
        By.ID,
        "consultar"
    ).click()

    time.sleep(1)

    resultado = driver.find_element(
        By.ID,
        "consulta"
    ).text

    #print(resultado)

    assert "mouse" in resultado.lower()

    print(
        "Caso 4: Consulta inventario correcta"
    )

# Prueba actualizar stock

def prueba_actualizar_stock():

    iniciar_sesion()

    driver.find_element(
        By.ID,
        "codigoStock"
    ).send_keys("P001")

    driver.find_element(
        By.ID,
        "nuevoStock"
    ).send_keys("30")

    driver.find_element(
        By.ID,
        "actualizar"
    ).click()

    time.sleep(1)

    resultado = driver.find_element(
        By.ID,
        "stockResultado"
    ).text

    #print(resultado)

    assert "actualizado" in resultado

    print(
        "Caso 5: Actualización stock correcto"
    )

# Ejecucion

try:

    prueba_login()

    prueba_registro_producto()

    prueba_precio_invalido()

    prueba_consulta_inventario()

    prueba_actualizar_stock()


except Exception as error:

    print(
        "X Prueba fallida:"
    )

    print(type(error))
    print(error)


finally:

    driver.quit()