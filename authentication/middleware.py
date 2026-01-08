from django.utils.deprecation import MiddlewareMixin
from django.http import JsonResponse
import jwt
from django.conf import settings
from authentication.models import User


class JWTAuthenticationMiddleware(MiddlewareMixin):
    """
    Middleware для автоматической аутентификации пользователя по JWT токену.
    Устанавливает request.user перед обработкой запроса.
    """
    
    def process_request(self, request):
        """Извлекает токен из заголовка Authorization и устанавливает request.user"""
        auth_header = request.META.get('HTTP_AUTHORIZATION', '')
        
        if not auth_header.startswith('Bearer '):
            request.user = None
            return None
        
        token = auth_header.split(' ')[1] if len(auth_header.split(' ')) > 1 else None
        
        if not token:
            request.user = None
            return None
        
        try:
            payload = jwt.decode(
                token,
                settings.JWT_SECRET_KEY,
                algorithms=[settings.JWT_ALGORITHM]
            )
            user_id = payload.get('user_id')
            
            if user_id:
                try:
                    user = User.objects.get(id=user_id, is_active=True)
                    request.user = user
                except User.DoesNotExist:
                    request.user = None
            else:
                request.user = None
                
        except jwt.ExpiredSignatureError:
            request.user = None
        except jwt.InvalidTokenError:
            request.user = None
        
        return None

