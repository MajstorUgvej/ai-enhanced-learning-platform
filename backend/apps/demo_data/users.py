from apps.accounts.models import AccountType, User

ADMIN_EMAIL = "admin@example.com"

TEACHERS = [("Milica", "Đorđević"), ("Nikola", "Šarić")]
TAS = [("Jovana", "Čolić")]
STUDENTS = [
    ("Ana", "Anđelković"),
    ("Marko", "Babić"),
    ("Jelena", "Cvetković"),
    ("Stefan", "Čavić"),
    ("Teodora", "Ćirić"),
    ("Luka", "Dimitrijević"),
    ("Sara", "Đukić"),
    ("Filip", "Erić"),
    ("Mina", "Filipović"),
    ("Vuk", "Gajić"),
    ("Katarina", "Hadžić"),
    ("Petar", "Ilić"),
    ("Tijana", "Jovanović"),
    ("Uroš", "Kovačević"),
    ("Marija", "Lazić"),
    ("Ognjen", "Ljubić"),
    # Same name on purpose: only the email and index differ
    ("Marko", "Marković"),
    ("Marko", "Marković"),
    ("Nevena", "Nikolić"),
    ("Aleksa", "Njegić"),
    ("Ivana", "Obradović"),
    ("Dušan", "Petrović"),
    ("Sofija", "Radić"),
    ("Lazar", "Stanković"),
    ("Dunja", "Šešelj"),
    ("Vasilije", "Todorović"),
    ("Anđela", "Uzelac"),
    ("Mihajlo", "Vuković"),
    ("Isidora", "Zdravković"),
    ("Željko", "Živković"),
]


def seed_users(admin_password):
    """Creates the sample users that don't exist yet and returns how many it created."""
    existing = set(User.objects.values_list("email", flat=True))
    created = 0

    if ADMIN_EMAIL not in existing:
        User.objects.create_superuser(
            ADMIN_EMAIL, admin_password, first_name="Platform", last_name="Admin"
        )
        created += 1

    for user in _users():
        # The login name on the local login server
        user["email"] = f"{user['cognito_sub']}@example.com"
        if user["email"] not in existing:
            User.objects.create_user(**user)
            created += 1

    return created


def _users():
    for number, (first_name, last_name) in enumerate(TEACHERS, start=1):
        yield {
            "cognito_sub": f"teacher{number}",
            "account_type": AccountType.TEACHER,
            "first_name": first_name,
            "last_name": last_name,
        }
    for number, (first_name, last_name) in enumerate(TAS, start=1):
        yield {
            "cognito_sub": f"ta{number}",
            "account_type": AccountType.TA,
            "first_name": first_name,
            "last_name": last_name,
            "index": f"MA{number:03}2026",
        }
    for number, (first_name, last_name) in enumerate(STUDENTS, start=1):
        yield {
            "cognito_sub": f"student{number}",
            "account_type": AccountType.STUDENT,
            "first_name": first_name,
            "last_name": last_name,
            # Special cases: student29 has no index, student30 is deactivated
            "index": None if number == 29 else f"RA{number:03}2026",
            "is_active": number != 30,
        }
