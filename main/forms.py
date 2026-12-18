from django.forms import ModelForm, Select, TextInput, Textarea
from main.models import Experience, Skills


class SkillsForm(ModelForm):
    class Meta:
        model = Skills
        fields = [
            "title",
            "description",
            "category",
        ]

        labels = {
            "title": "Skill Name",
            "description": "Skill Description",
            "category": "Skill Level",
        }

        widgets = {
            "title": TextInput(
                attrs={
                    "placeholder": "Skill Name",
                    "maxlength": 255,
                }
            ),
            "description": Textarea(
                attrs={
                    "placeholder": "Describe this skill and its uses...",
                    "rows": 3,
                }
            ),
            "category": Select(),
        }


class ExperienceForm(ModelForm):
    class Meta:
        model = Experience
        fields = [
            "title",
            "description",
            "category",
        ]

        labels = {
            "title": "Experience Title",
            "description": "Experience Description",
            "category": "Type",
        }

        widgets = {
            "title": TextInput(
                attrs={
                    "placeholder": "Experience title",
                    "maxlength": 255,
                }
            ),
            "description": Textarea(
                attrs={
                    "placeholder": "Describe this experience and your role...",
                    "rows": 3,
                }
            ),
            "category": Select(),
        }
