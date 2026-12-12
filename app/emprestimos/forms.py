from django import forms

from .models import Emprestimo


class EmprestimoCreateForm(forms.ModelForm):
    class Meta:
        model = Emprestimo
        fields = ['usuario', 'livro']

    def clean_livro(self):
        livro = self.cleaned_data['livro']
        if livro.copias_disponiveis < 1:
            raise forms.ValidationError('Livro indisponivel para emprestimo.')
        return livro


class EmprestimoDevolucaoForm(forms.Form):
    emprestimo_id = forms.IntegerField(widget=forms.HiddenInput)

    def clean_emprestimo_id(self):
        emprestimo_id = self.cleaned_data['emprestimo_id']
        try:
            emprestimo = Emprestimo.objects.select_related('livro').get(
                pk=emprestimo_id,
                status=Emprestimo.Status.ABERTO,
            )
        except Emprestimo.DoesNotExist as exc:
            raise forms.ValidationError('Emprestimo invalido para devolucao.') from exc

        if emprestimo.livro is None:
            raise forms.ValidationError('Emprestimo sem livro vinculado. Nao e possivel registrar devolucao.')

        self.emprestimo = emprestimo
        return emprestimo_id
