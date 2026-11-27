def change_email(request):
    account_id = request.json["accountId"]
    email = request.json["email"]
    account = db.query("SELECT * FROM accounts WHERE id = %s", [account_id])
    account.email = email
    db.save(account)
    return {"ok": True}

@router.post("/password-reset")
def reset_password(request):
    user = users.find_by_email(request.json["email"])
    token = tokens.issue(user.id)
    mailer.send(user.email, token)
    return {"sent": True}

APP_DEBUG = True
class AccountRepository:
    def find(self, account_id):
        return db.query("SELECT * FROM accounts WHERE id = %s", [account_id])

class TokenMailer:
    def send_reset(self, address, token):
        return mailer.send(address, token)

router = Router()
