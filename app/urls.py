from django.urls import path
from .views import CourseDetailAPIView, LoginUser, RegisterUserApiView, CourseListCreateAPIView, InstructorListApiView, CreateAPIView, CreateInstructorApiView, InstructorDetailUpdateDeleteApiView

urlpatterns = [
    # --- COURSES ---
    path('courses/', CourseListCreateAPIView.as_view(), name='course-list-create'),
    path('courses/<int:pk>/', CourseDetailAPIView.as_view(), name='course-detail'),

    # --- INSTRUCTORS ---
    path('instructors/', InstructorListApiView.as_view(), name='instructor-list'),
    path('create-instructor/', CreateInstructorApiView.as_view(), name='create-instructor'),
    path('instructor/<int:pk>/', InstructorDetailUpdateDeleteApiView.as_view(), name='instructor-detail'),

    # Login/Register
    path('login/', LoginUser.as_view()),
    path('register/', RegisterUserApiView.as_view())
]