# predictions/pagination.py

from rest_framework.pagination import PageNumberPagination


class HousePredictionPagination(PageNumberPagination):
    page_size = 5                   #5 records per page
    page_size_query_param = 'size' 
    max_page_size = 50