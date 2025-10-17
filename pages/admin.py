from django.contrib import admin
from .models import TeamMember, Program, Resource, ContactMessage

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ['name', 'position', 'order', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'position']
    ordering = ['order', 'name']

@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ['title', 'target_audience', 'order', 'is_active']
    list_filter = ['is_active']
    search_fields = ['title', 'target_audience']
    prepopulated_fields = {'slug': ('title',)}
    ordering = ['order', 'title']

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'resource_type', 'downloads', 'created_at']
    list_filter = ['resource_type', 'created_at']
    search_fields = ['title', 'description']

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    actions = ['mark_as_read']

    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
    mark_as_read.short_description = "Mark selected messages as read"
