from authentication.models import CustomUserContributer, CustomUserOrganizer

def get_user_role(user: User) -> str:
    """
    Determine the account type of a user.

    Checks whether the user has an associated Organizer or
    Contributor model instance.

    Arguments:
        user (User): The user whose account type should be determined.

    Returns:
        str: The account type (Organizer, Contributor or Unknown).
    """

    if CustomUserOrganizer.objects.filter(pk=user.pk).exists():
        return "Organizer"

    elif CustomUserContributer.objects.filter(pk=user.pk).exists():
        return "Contributor"

    return "Unknown"