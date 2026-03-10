from django import forms
from .models import AdmissionApplication

GENDER_CHOICES = [('Male', 'Male'), ('Female', 'Female'), ('Others', 'Others')]
RELIGION_CHOICES = [
    ('Hindu', 'Hindu'), ('Muslim', 'Muslim'), ('Christian', 'Christian'), 
    ('Sikh', 'Sikh'), ('Buddhist', 'Buddhist'), ('Jain', 'Jain'), ('Others', 'Others')
]
COMMUNITY_CHOICES = [
    ('OC', 'OC'), ('BC', 'BC'), ('BCM', 'BCM'), ('MBC', 'MBC'), 
    ('DNC', 'DNC'), ('SC', 'SC'), ('SCA', 'SCA'), ('ST', 'ST'), ('Others', 'Others')
]
STATE_CHOICES = [
    ('Tamil Nadu', 'Tamil Nadu'), ('Kerala', 'Kerala'), ('Karnataka', 'Karnataka'), 
    ('Andhra Pradesh', 'Andhra Pradesh'), ('Telangana', 'Telangana'), 
    ('Maharashtra', 'Maharashtra'), ('Others', 'Others')
]
DISTRICT_CHOICES = [
    ('Ariyalur', 'Ariyalur'), ('Chengalpattu', 'Chengalpattu'), ('Chennai', 'Chennai'), 
    ('Coimbatore', 'Coimbatore'), ('Cuddalore', 'Cuddalore'), ('Dharmapuri', 'Dharmapuri'), 
    ('Dindigul', 'Dindigul'), ('Erode', 'Erode'), ('Kallakurichi', 'Kallakurichi'), 
    ('Kanchipuram', 'Kanchipuram'), ('Kanyakumari', 'Kanyakumari'), ('Karur', 'Karur'), 
    ('Krishnagiri', 'Krishnagiri'), ('Madurai', 'Madurai'), ('Mayiladuthurai', 'Mayiladuthurai'), 
    ('Nagapattinam', 'Nagapattinam'), ('Namakkal', 'Namakkal'), ('Nilgiris', 'Nilgiris'), 
    ('Perambalur', 'Perambalur'), ('Pudukkottai', 'Pudukkottai'), ('Ramanathapuram', 'Ramanathapuram'), 
    ('Ranipet', 'Ranipet'), ('Salem', 'Salem'), ('Sivaganga', 'Sivaganga'), ('Tenkasi', 'Tenkasi'), 
    ('Thanjavur', 'Thanjavur'), ('Theni', 'Theni'), ('Thoothukudi', 'Thoothukudi'), 
    ('Tiruchirappalli', 'Tiruchirappalli'), ('Tirunelveli', 'Tirunelveli'), ('Tirupathur', 'Tirupathur'), 
    ('Tiruppur', 'Tiruppur'), ('Tiruvallur', 'Tiruvallur'), ('Tiruvannamalai', 'Tiruvannamalai'), 
    ('Tiruvarur', 'Tiruvarur'), ('Vellore', 'Vellore'), ('Viluppuram', 'Viluppuram'), 
    ('Virudhunagar', 'Virudhunagar'), ('Others', 'Others')
]
BRANCH_CHOICES = [
    ('', 'Select Branch'),
    ('Civil Engineering', 'Civil Engineering'),
    ('Computer Science and Engineering', 'Computer Science and Engineering'),
    ('Electronics & Communication Engineering', 'Electronics & Communication Engineering'),
    ('Electrical and Electronics Engineering', 'Electrical and Electronics Engineering'),
    ('Mechanical Engineering', 'Mechanical Engineering'),
    ('Aeronautical Engineering', 'Aeronautical Engineering'),
    ('Applied Electronics', 'Applied Electronics'),
    ('Manufacturing Engineering', 'Manufacturing Engineering'),
    ('Structural Engineering', 'Structural Engineering'),
]

class AdmissionForm(forms.ModelForm):
    gender = forms.ChoiceField(choices=[('', 'Select Gender')] + GENDER_CHOICES)
    religion = forms.ChoiceField(choices=[('', 'Select Religion')] + RELIGION_CHOICES)
    community = forms.ChoiceField(choices=[('', 'Select Community')] + COMMUNITY_CHOICES)
    state = forms.ChoiceField(choices=[('', 'Select State')] + STATE_CHOICES)
    district = forms.ChoiceField(choices=[('', 'Select District')] + DISTRICT_CHOICES)
    branch_preferred = forms.ChoiceField(choices=BRANCH_CHOICES)

    class Meta:
        model = AdmissionApplication
        # Exclude both admin-only fields and auto-set fields
        exclude = ('created_at', 'status')
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
            'declaration_accepted': forms.CheckboxInput(attrs={'required': 'required'}),
            'same_as_permanent': forms.CheckboxInput(attrs={'onclick': 'copyAddress()'}),
            'residence_address': forms.Textarea(attrs={'rows': 3}),
            'permanent_address': forms.Textarea(attrs={'rows': 3}),
        }
    
    def clean_gender(self):
        val = self.cleaned_data.get('gender')
        if not val:
            raise forms.ValidationError("Please select a gender.")
        return val

    def clean_religion(self):
        val = self.cleaned_data.get('religion')
        if not val:
            raise forms.ValidationError("Please select a religion.")
        return val

    def clean_community(self):
        val = self.cleaned_data.get('community')
        if not val:
            raise forms.ValidationError("Please select a community.")
        return val

    def clean_state(self):
        val = self.cleaned_data.get('state')
        if not val:
            raise forms.ValidationError("Please select a state.")
        return val

    def clean_district(self):
        val = self.cleaned_data.get('district')
        if not val:
            raise forms.ValidationError("Please select a district.")
        return val

    def clean_branch_preferred(self):
        val = self.cleaned_data.get('branch_preferred')
        if not val:
            raise forms.ValidationError("Please select a preferred branch.")
        return val
