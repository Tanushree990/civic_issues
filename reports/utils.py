# from django.core.mail import send_mail
# from django.conf import settings
# from django.template.loader import render_to_string
# import logging

# logger = logging.getLogger(__name__)

# def send_issue_status_email(issue, update, domain='localhost:8000'):
#     """Send email notification when issue status changes"""
#     try:
#         subject = f'Issue Update: {issue.title}'
#         context = {
#             'issue': issue,
#             'update': update,
#             'user': issue.reporter,
#             'domain': domain
#         }
#         html_message = render_to_string('emails/issue_update.html', context)
#         plain_message = render_to_string('emails/issue_update.txt', context)
        
#         send_mail(
#             subject=subject,
#             message=plain_message,
#             from_email=settings.DEFAULT_FROM_EMAIL,
#             recipient_list=[issue.reporter.email],
#             html_message=html_message,
#             fail_silently=True,
#         )
#         return True
#     except Exception as e:
#         logger.error(f"Failed to send email: {e}")
#         return False

# def notify_issue_update(issue, update, author):
#     """Notify relevant users about issue updates"""
#     from channels.layers import get_channel_layer
#     from asgiref.sync import async_to_sync
    
#     # Email notification to reporter
#     if issue.reporter.notifications_enabled and issue.reporter.email:
#         send_issue_status_email(issue, update)
    
#     # WebSocket notification
#     try:
#         channel_layer = get_channel_layer()
#         async_to_sync(channel_layer.group_send)(
#             f"user_{issue.reporter.id}_notifications",
#             {
#                 "type": "send_notification",
#                 "title": "Issue Updated",
#                 "message": f"Your issue '{issue.title}' has been updated",
#                 "issue_id": issue.id
#             }
#         )
#     except Exception as e:
#         logger.error(f"WebSocket notification failed: {e}")

from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
import logging

logger = logging.getLogger(__name__)

def send_issue_status_email(issue, update, domain='localhost:8000'):
    """Send email notification when issue status changes"""
    try:
        subject = f'Issue Update: {issue.title}'
        context = {
            'issue': issue,
            'update': update,
            'user': issue.reporter,
            'domain': domain
        }
        
        # Try to render templates, but don't fail if they don't exist
        try:
            html_message = render_to_string('emails/issue_update.html', context)
            plain_message = render_to_string('emails/issue_update.txt', context)
        except:
            # Fallback simple message
            plain_message = f"""Issue Update: {issue.title}
            
Hello {issue.reporter.username},

There's an update on your reported issue:

Issue: {issue.title}
Status: {issue.get_status_display()}
Update: {update.comment}

View details: http://{domain}{issue.get_absolute_url()}

Thank you for helping improve our community!
"""
            html_message = None
        
        send_mail(
            subject=subject,
            message=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[issue.reporter.email],
            html_message=html_message,
            fail_silently=True,  # Don't raise errors if email fails
        )
        return True
    except Exception as e:
        logger.error(f"Failed to send email: {e}")
        return False

def notify_issue_update(issue, update, author):
    """Notify relevant users about issue updates"""
    try:
        # Email notification to reporter
        if hasattr(issue.reporter, 'notifications_enabled') and issue.reporter.notifications_enabled and issue.reporter.email:
            send_issue_status_email(issue, update)
        
        # WebSocket notification (only if channels is installed)
        try:
            from channels.layers import get_channel_layer
            from asgiref.sync import async_to_sync
            
            channel_layer = get_channel_layer()
            async_to_sync(channel_layer.group_send)(
                f"user_{issue.reporter.id}_notifications",
                {
                    "type": "send_notification",
                    "title": "Issue Updated",
                    "message": f"Your issue '{issue.title}' has been updated",
                    "issue_id": issue.id
                }
            )
        except ImportError:
            # Channels not installed, skip WebSocket notifications
            pass
        except Exception as e:
            logger.error(f"WebSocket notification failed: {e}")
            
    except Exception as e:
        logger.error(f"Notification failed: {e}")