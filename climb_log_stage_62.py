# === Stage 62: Профили пользователей ===
# Project: ClimbLog
import json
import os
from dataclasses import dataclass, field, asdict
from datetime import datetime


@dataclass
class UserProfile:
    name: str
    email: str = ""
    password: str = ""
    routes: list = field(default_factory=list)
    attempts: list = field(default_factory=list)

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        return cls(**data)


class ProfileStore:
    def __init__(self, storage_path="profiles.json"):
        self.storage_path = storage_path
        self.profiles = self._load()
        self.active_id = self._load_active_id()

    def _load(self):
        if os.path.exists(self.storage_path):
            with open(self.storage_path, "r", encoding="utf-8") as f:
                return json.load(f)
        return {"profiles": {}, "active_id": None}

    def _save(self):
        with open(self.storage_path, "w", encoding="utf-8") as f:
            json.dump(self, f, indent=2, ensure_ascii=False)

    def list_profiles(self):
        return list(self.profiles.values())

    def get_profile(self, profile_id):
        return self.profiles.get(profile_id)

    def create_profile(self):
        new_id = str(len(self.profiles) + 1)
        profile = UserProfile(name="")
        self.profiles[new_id] = profile
        self.active_id = new_id
        self._save()
        return new_id

    def save_profile(self, profile_id):
        if profile_id in self.profiles:
            self.profiles[profile_id].save()
            self._save()

    def set_active(self, profile_id):
        if profile_id in self.profiles:
            self.active_id = profile_id
            self._save()

    def delete_profile(self, profile_id):
        if profile_id == self.active_id:
            self.active_id = next(iter(self.profiles), None)
        self.profiles.pop(profile_id, None)
        self._save()

    def get_active_profile(self):
        return self.get_profile(self.active_id)
