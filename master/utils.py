def get_user_display_name(user):
    if user:
        full_name = f"{user.first_name} {user.last_name}".strip()
        return full_name if full_name else user.email
    return None