from django.urls import path
from general.views import HomepageView, BlogView, BlogdetailsView, PortfoliodetailsView, ServicedetailsView,ServiceView, TeamView, AboutView, portfolioView, ContactView

urlpatterns = [
    path('', HomepageView.as_view(), 
         name='home'),
    
    path('blog', BlogView.as_view(), 
         name='blog'),
    
    path('blogdetails', BlogdetailsView.as_view(), 
         name='blogdetails'),
    
    path('portfoliodetails', PortfoliodetailsView.as_view(), 
         name='portfoliodetails'),
    
    path("servicedetails", ServicedetailsView.as_view(), 
         name="servicedetails"),
    path("service", ServiceView.as_view(),
         name="service"),
    
    path("team", TeamView.as_view(),
         name="team"),
    
    path('about', AboutView.as_view(), 
         name='about'),
    
    path('portfolio', portfolioView.as_view(), 
         name='portfolio'),
    
   path('contact', ContactView.as_view(), 
         name='contact'), 
]    