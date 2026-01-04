#Анастасия Раскошная, 39-когорта, финальный проект. Инженер по тестированию плюс.

import sender_stand_request2

# Импортируем модуль data1, в котором определены данные, необходимые для HTTP-запросов.
import data2

def create_order_get_track():
    order_response = sender_stand_request2.post_new_order(data2.order_body)
    return order_response.json()["track"]


def test_create_order_get_success_response():
    # В переменную order_response сохраняется результат запроса на создание заказа
    track = create_order_get_track() 
    order_response = sender_stand_request2.get_order_track(track)

    # Проверяется, что код ответа равен 200
    assert order_response.status_code == 200
    