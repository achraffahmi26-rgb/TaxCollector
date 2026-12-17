from django.contrib.auth import get_user_model, login

class AutoLoginMiddleware:
    """
    Middleware pour connecter automatiquement l'utilisateur admin.
    Cela permet de bypasser le statut 'Visiteur'.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Force login as admin even if they are logged in as someone else (like visiteur)
        if not request.user.is_authenticated or request.user.username != 'admin':
            User = get_user_model()
            try:
                # Récupère l'utilisateur 'admin'
                user = User.objects.get(username='admin')
                # Authentification automatique
                login(request, user, backend='django.contrib.auth.backends.ModelBackend')
            except User.DoesNotExist:
                pass
        
        response = self.get_response(request)
        return response
