import sender_stand_request
import data

def get_kit_body(kit_name):
    current_body = data.kit_body.copy()
    current_body["name"] = kit_name
    return current_body

# Función de prueba positiva
def positive_assert(kit_name):
    kit_body = get_kit_body(kit_name)
    kit_response = sender_stand_request.post_new_kit(kit_body)

    print('Status code:',kit_response.status_code)
    assert kit_response.status_code == 201

def negative_assert_code_400(kit_name):
    kit_body = get_kit_body(kit_name)
    kit_response = sender_stand_request.post_new_kit(kit_body)

    print('Status code:', kit_response.status_code)
    assert kit_response.status_code == 400


# Prueba 1 El número permitido de caracteres (1)
def test_create_kit_name_1_letter():
    positive_assert("a")

# Prueba 2 El número permitido de caracteres (511)
def test_create_kit_name_max_letters():
    positive_assert("AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabC")

# Prueba 3 El número de caracteres es menor que la cantidad permitida (0)
def test_create_kit_name_0_letters():
    negative_assert_code_400("")

# Prueba 4 El número de caracteres es mayor que la cantidad permitida (512)
def test_create_kit_name_upper_letters():
    negative_assert_code_400("AabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabC")

# Prueba 5 Se permiten caracteres especiales:
def test_create_kit_name_special_characters():
    positive_assert("'№%@',")

# Prueba 6 Se permiten números
def test_create_kit_name_with_spaces():
    positive_assert(" A Aaa ")

# Prueba 7 El parámetro no se pasa en la solicitud
def test_create_kit_name_with_numbers():
    positive_assert("123")

# Prueba 8 El parámetro no se pasa en la solicitud
def test_create_kit_empty_field():
    negative_assert_code_400({})

# Prueba 9	Se ha pasado un tipo de parámetro diferente (número
def test_create_kit_name_int_field():
    negative_assert_code_400(123)