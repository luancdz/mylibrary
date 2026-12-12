from django import forms
import re

from .models import Usuario


class UsuarioForm(forms.ModelForm):
    TELEFONE_REGEX = re.compile(r'^(?:\+55\s?)?(?:\(?\d{2}\)?\s?)(?:9\d{4}|[2-5]\d{3})-?\d{4}$')

    class Meta:
        model = Usuario
        fields = ['nome', 'identificacao', 'contato']
        labels = {
            'identificacao': 'CPF',
            'contato': 'Contato',
        }

    def clean_identificacao(self):
        cpf = re.sub(r'\D', '', self.cleaned_data['identificacao'])
        if not self._cpf_valido(cpf):
            raise forms.ValidationError('Informe um CPF valido.')
        return cpf

    def clean_contato(self):
        contato = self.cleaned_data['contato'].strip()
        if not self.TELEFONE_REGEX.fullmatch(contato):
            raise forms.ValidationError('Informe um numero de contato valido com DDD.')
        return contato

    @staticmethod
    def _cpf_valido(cpf):
        if len(cpf) != 11 or cpf == cpf[0] * 11:
            return False

        soma_primeiro = sum(int(digito) * peso for digito, peso in zip(cpf[:9], range(10, 1, -1)))
        primeiro_digito = (soma_primeiro * 10) % 11
        if primeiro_digito == 10:
            primeiro_digito = 0

        soma_segundo = sum(int(digito) * peso for digito, peso in zip(cpf[:10], range(11, 1, -1)))
        segundo_digito = (soma_segundo * 10) % 11
        if segundo_digito == 10:
            segundo_digito = 0

        return cpf[-2:] == f'{primeiro_digito}{segundo_digito}'
