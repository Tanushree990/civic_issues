from django import forms
from .models import IssueReport, IssueUpdate, IssueCategory

class IssueReportForm(forms.ModelForm):
    class Meta:
        model = IssueReport
        fields = ['title', 'description', 'category', 'photo', 'audio_note', 'address', 'location_lat', 'location_lng']
        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 4, 
                'placeholder': 'Describe the issue in detail...',
                'class': 'form-control'
            }),
            'address': forms.TextInput(attrs={
                'placeholder': 'Street address or location description',
                'class': 'form-control'
            }),
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Brief description of the issue'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Get all active categories
        self.fields['category'].queryset = IssueCategory.objects.all()
        self.fields['category'].empty_label = "Select a category"
        self.fields['category'].widget.attrs.update({'class': 'form-select'})
        
        # Add CSS classes to other fields
        self.fields['photo'].widget.attrs.update({'class': 'form-control'})
        self.fields['audio_note'].widget.attrs.update({'class': 'form-control'})
        self.fields['location_lat'].widget.attrs.update({'class': 'form-control', 'step': 'any'})
        self.fields['location_lng'].widget.attrs.update({'class': 'form-control', 'step': 'any'})

class IssueUpdateForm(forms.ModelForm):
    class Meta:
        model = IssueUpdate
        fields = ['comment', 'status_change']
        widgets = {
            'comment': forms.Textarea(attrs={
                'rows': 3, 
                'placeholder': 'Add an update or comment...',
                'class': 'form-control'
            }),
            'status_change': forms.Select(attrs={'class': 'form-select'})
        }