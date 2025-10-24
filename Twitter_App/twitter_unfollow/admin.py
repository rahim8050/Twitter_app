from django.contrib import admin

from twitter_unfollow.models import FollowerSnapshot


@admin.register(FollowerSnapshot)
class FollowerSnapshotAdmin(admin.ModelAdmin):
    list_display = ("owner_user_id", "snapshot_at")
    readonly_fields = ("snapshot_at",)
