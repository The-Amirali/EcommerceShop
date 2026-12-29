from django import forms

class CartAddForm(forms.Form):
    quantity = forms.IntegerField(
        label='Quantity', min_value=1, max_value=10, initial=1,
        widget=forms.NumberInput(attrs={'class': 'form-control input-number quantity'}),
    )

class CouponAddForm(forms.Form):
    code = forms.CharField(
        max_length=10,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Coupon code'}),
    )
