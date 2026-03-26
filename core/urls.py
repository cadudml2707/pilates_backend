from rest_framework.routers import DefaultRouter
from .views import UsuarioViewSet, PacienteViewSet, AgendamentoViewSet, AtendimentoViewSet

router = DefaultRouter()

router.register('usuarios', UsuarioViewSet)
router.register('pacientes', PacienteViewSet)
router.register('agendamentos', AgendamentoViewSet)
router.register('atendimentos', AtendimentoViewSet)

urlpatterns = router.urls