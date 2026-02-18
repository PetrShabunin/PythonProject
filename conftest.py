# import pytest
#
# @pytest.fixture(scope='module')
# def setup_and_teardown(request):
#     print("Подготовка")
#     resource = {"connected": True}
#
#     def clear_connection():
#         print("Очистка")
#         resource["connected"] = False
#
#     request.addfinalizer(clear_connection)
