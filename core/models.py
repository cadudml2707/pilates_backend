from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    """
    Modelo customizado de usuário.
    É aqui que definimos os perfis que terão acesso ao sistema para logar-se.
    """
    class Perfis(models.TextChoices):
        GESTOR = 'GESTOR', 'Gestor'
        FISIOTERAPEUTA = 'FISIOTERAPEUTA', 'Fisioterapeuta'
        ATENDENTE = 'ATENDENTE', 'Atendente'

    perfil = models.CharField(
        max_length=20,
        choices=Perfis.choices,
        default=Perfis.ATENDENTE,
        verbose_name='Perfil de Acesso'
    )

    def __str__(self):
        return f"{self.username} ({self.get_perfil_display()})"


class Paciente(models.Model):
    """
    Paciente não precisa de login no sistema, logo não herda de AbstractUser.
    Guarda apenas os dados cadastrais.
    """
    nome = models.CharField(max_length=255)
    telefone = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.nome


class Agendamento(models.Model):
    """
    Agendamento feito pela Atendente (ou outro perfil).
    Vincula um Profissional (Fisioterapeuta), um Paciente (Aluno) e a Data.
    """
    profissional = models.ForeignKey(
        Usuario, 
        on_delete=models.CASCADE, 
        limit_choices_to={'perfil': Usuario.Perfis.FISIOTERAPEUTA},
        related_name='agendamentos_como_profissional'
    )
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='agendamentos')
    data_hora = models.DateTimeField(verbose_name="Data e Hora do Agendamento")

    def __str__(self):
        return f"{self.paciente.nome} com {self.profissional.username} em {self.data_hora.strftime('%d/%m/%Y %H:%M')}"


class Atendimento(models.Model):
    """
    Gerado a cada atualização no status do aluno/paciente.
    Junta o paciente, o fisioterapeuta (através do agendamento ou diretamente) e o status.
    """
    agendamento = models.OneToOneField(Agendamento, on_delete=models.CASCADE, related_name='atendimento')
    status = models.CharField(max_length=100)
    observacoes_fisioterapeuta = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Atendimento de {self.agendamento.paciente.nome} - Status: {self.status}"
