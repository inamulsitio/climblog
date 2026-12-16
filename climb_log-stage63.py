# === Stage 63: Роли доступа ===
# Project: ClimbLog
class Role:
    """Base role with a name and a set of granted permissions."""

    def __init__(self, name, permissions):
        self.name = name
        self.permissions = set(permissions)

    def has_permission(self, permission):
        return permission in self.permissions


class Reader(Role):
    """Read-only role: can inspect data but cannot modify anything."""

    def __init__(self, name="reader"):
        super().__init__(name, {"read"})


class Editor(Role):
    """Editor role: can read and modify routes, attempts, and gear."""

    def __init__(self, name="editor"):
        super().__init__(name, {"read", "edit", "create"})


class Admin(Role):
    """Administrator role: full access to every action."""

    def __init__(self, name="admin"):
        super().__init__(name, {"read", "edit", "create", "delete", "manage_roles"})


class AuthorizationError(Exception):
    """Raised when a role lacks the permission required for an action."""

    def __init__(self, subject, action, role_name):
        self.subject = subject
        self.action = action
        self.role_name = role_name
        message = (
            f"Access denied: role '{role_name}' cannot {action} "
            f"because it does not have the required permission."
        )
        super().__init__(message)


def authorize(role, permission, subject, action):
    """Check whether a role holds a permission before an action runs.

    Returns True when the action may proceed and raises AuthorizationError
    otherwise.
    """
    if not isinstance(role, Role):
        raise AuthorizationError("actor", action, type(role).__name__)
    if role.has_permission(permission):
        return True
    raise AuthorizationError(subject, action, role.name)


def require_read(role, subject):
    authorize(role, "read", subject, "read")


def require_edit(role, subject):
    authorize(role, "edit", subject, "edit")


def require_create(role, subject):
    authorize(role, "create", subject, "create")


def require_delete(role, subject):
    authorize(role, "delete", subject, "delete")


def require_manage_roles(role):
    authorize(role, "manage_roles", "role system", "manage_roles")
