from django.shortcuts import render
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.views.generic import TemplateView, CreateView, UpdateView
from .models import Contact
from .forms import ContactForm
from ajax_datatable.views import AjaxDatatableView

from django.views.generic import DeleteView
from django.urls import reverse_lazy

class ContactDeleteView(DeleteView):
    model = Contact                 
    success_url = reverse_lazy('contact-list')

    def delete(self, request, *args, **kwargs):
        self.object = self.get_object()
        self.object.delete()
        return JsonResponse({'success': True})


class ContactListView(TemplateView):
    template_name = 'contact/contacts.html'
                                  
class ContactAjaxDatatableView(AjaxDatatableView):
    model = Contact
    title = 'Contact List'
    initial_order = [["pk", "asc"]]

    column_defs = [
        {'name': 'name', 'visible': True, 'searchable': True},
        {'name': 'phone_number', 'visible': True, 'searchable': True},
        {'name': 'email', 'visible': True, 'searchable': True},
        {'name': 'contact_group', 'visible': True, 'foreign_field': 'contact_group__name'},
        {'name': 'contact_picture', 'visible': True, 'searchable':False},
        {'name': 'actions', 'visible': True},
    ]

    def customize_row(self, row, obj):

        if obj.contact_picture:
            row['contact_picture'] = (
                f"<img src='{obj.contact_picture.url}' width='50' height='50' "
                f"style='border-radius:50%; object-fit:cover;'/>"
            )
        else:
            row['contact_picture'] = (
                "<img src='/static/img/default_avatar.jpg' width='50' height='50' "
                "style='border-radius:50%; object-fit:cover;'/>"
            )

        row['actions'] = f"""
            <button class='edit-btn btn btn-sm btn-warning' data-id='{obj.id}'>Edit</button>
            <button class='delete-btn btn btn-sm btn-danger' data-id='{obj.id}'>Delete</button>
        """
        return row


class ContactUpdateView(UpdateView):
    model = Contact
    form_class = ContactForm
    template_name = 'contact/contact_form.html'
                                     
    def get(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = self.form_class(instance=self.object)
        html_form = render_to_string(self.template_name, {'form': form}, request=request)
        return JsonResponse({'html_form': html_form})

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = self.form_class(request.POST, request.FILES, instance=self.object)
        if form.is_valid():
            form.save()
            return JsonResponse({'success': True})
        html_form = render_to_string(self.template_name, {'form': form}, request=request)
        return JsonResponse({'success': False, 'html_form': html_form})



class ContactCreateView(CreateView):
    model = Contact
    form_class = ContactForm
    template_name = 'contact/contact_form.html'

    def get(self, request, *args, **kwargs):
        form = self.form_class()
        html_form = render_to_string(self.template_name, {'form': form}, request=request)
        return JsonResponse({'html_form': html_form})
                                   
    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return JsonResponse({'success': True})
        html_form = render_to_string(self.template_name, {'form': form}, request=request)
        return JsonResponse({'success': False, 'html_form': html_form})