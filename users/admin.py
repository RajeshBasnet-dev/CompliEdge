from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, UserProfile, Team, TeamMembership, Company

# ---------------------------
# Custom User Admin
# ---------------------------
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_superuser', 'is_active')
    search_fields = ('username', 'email', 'first_name', 'last_name')

    fieldsets = (
        *UserAdmin.fieldsets,
        (
            'Custom Fields',
            {
                'fields': (
                    'role',        # User role: Admin, Manager, Employee, Auditor
                    'phone',
                    'department',
                    'position',
                    'mfa_enabled', # Multi-factor authentication enabled
                )
            }
        ),
    )

admin.site.register(User, CustomUserAdmin)
admin.site.register(UserProfile)

# ---------------------------
# Company Admin
# ---------------------------
@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'company_code', 'created_by', 'created_at')
    search_fields = ('company_name', 'company_code')
    list_filter = ('created_by',)

# ---------------------------
# Team Admin
# ---------------------------
@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name', 'company', 'join_code', 'created_by', 'created_at')
    search_fields = ('name', 'join_code')
    list_filter = ('company',)

    # Optional: auto-generate join code if empty
    def save_model(self, request, obj, form, change):
        if not obj.join_code:
            import uuid
            obj.join_code = str(uuid.uuid4()).split('-')[0]  # simple unique code
        super().save_model(request, obj, form, change)

# ---------------------------
# Team Membership Admin
# ---------------------------
@admin.register(TeamMembership)
class TeamMembershipAdmin(admin.ModelAdmin):
    list_display = ('user', 'team', 'is_owner', 'joined_at')
    search_fields = ('user__username', 'team__name')
    list_filter = ('is_owner', 'team__company')
