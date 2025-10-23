from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from .models import UserReputation, IssueReport, IssueUpdate

User = get_user_model()

@receiver(post_save, sender=User)
def create_user_reputation(sender, instance, created, **kwargs):
    """
    Automatically create UserReputation when a new User is created
    """
    if created:
        UserReputation.objects.get_or_create(user=instance)

@receiver(post_save, sender=IssueReport)
def update_reporter_reputation(sender, instance, created, **kwargs):
    """
    Update reporter's reputation when they report a new issue
    """
    if created:
        reputation, created = UserReputation.objects.get_or_create(user=instance.reporter)
        reputation.issues_reported += 1
        reputation.update_reputation()

@receiver(post_save, sender=IssueReport)
def auto_verify_trusted_reporters(sender, instance, created, **kwargs):
    """
    Auto-verify issues from trusted reporters
    """
    if created:
        try:
            reputation = UserReputation.objects.get(user=instance.reporter)
            if reputation.trusted_reporter and not instance.verified:
                # Use update to avoid recursive save
                IssueReport.objects.filter(id=instance.id).update(verified=True)
        except UserReputation.DoesNotExist:
            pass

@receiver(post_save, sender=IssueUpdate)
def handle_issue_status_change(sender, instance, created, **kwargs):
    """
    Handle additional logic when issue status changes via updates
    """
    if created and instance.status_change:
        # Additional logic can be added here for status changes
        # For example: send notifications, update analytics, etc.
        pass

@receiver(post_delete, sender=IssueReport)
def cleanup_issue_media(sender, instance, **kwargs):
    """
    Clean up associated files when an issue is deleted
    """
    if instance.photo:
        instance.photo.delete(save=False)
    if instance.audio_note:
        instance.audio_note.delete(save=False)