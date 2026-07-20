try:
    import redis
except Exception:
    redis = None
import time
import uuid
from config import Config

# Very small wrapper: if Redis configured use it, otherwise use in-memory dict
class SeatLock:
    def __init__(self):
        self.locks = {}
        self.redis = None
        if Config.REDIS_URL and redis:
            try:
                self.redis = redis.from_url(Config.REDIS_URL)
            except Exception:
                self.redis = None

    def _key(self, show_id, seat_label):
        return f"show:{show_id}:seat:{seat_label}"

    def lock(self, show_id, seats, user_id, ttl=180):
        # return lock_id or None if failure
        lock_id = str(uuid.uuid4())
        if self.redis:
            # try to set each key
            pipe = self.redis.pipeline()
            for s in seats:
                k = self._key(show_id, s)
                if self.redis.get(k):
                    return None
                pipe.set(k, lock_id, ex=ttl)
            pipe.execute()
            return lock_id
        else:
            # in-memory
            now = time.time()
            for s in seats:
                k = self._key(show_id, s)
                if k in self.locks and self.locks[k]['expires_at'] > now:
                    return None
            for s in seats:
                k = self._key(show_id, s)
                self.locks[k] = {'lock_id': lock_id, 'user_id': user_id, 'expires_at': now+ttl}
            return lock_id

    def release(self, show_id, seats, lock_id):
        if self.redis:
            for s in seats:
                k = self._key(show_id, s)
                val = self.redis.get(k)
                if val and val.decode() == lock_id:
                    self.redis.delete(k)
        else:
            for s in seats:
                k = self._key(show_id, s)
                if k in self.locks and self.locks[k]['lock_id'] == lock_id:
                    del self.locks[k]
