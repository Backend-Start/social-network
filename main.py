


class User:
    def __init__(self, username: str):
        self.username = username





class Post:
    def __init__(self, post_id, author, text):
        self.id = post_id
        self.author = author
        self.text = text
        self.likes = 0

    def like(self):
        self.likes += 1

    def edit(self, text):
        self.text = text

    def show_info(self):
        print(f"{self.id}. {self.author.username}: {self.text} ({self.likes} likes)")



class SocialNetwork:

    def __init__(self):
        self.posts = []
        self.next_id = 0

    def create_post(self, author, text):

        post = Post(self.next_id, author, text)

        self.next_id += 1

        self.posts.append(post)

        return post

    def get_posts(self):
        return self.posts


    def get_post(self, post_id):

        for post in self.posts:
            if post.id == post_id:
                return post

        return None

    def delete_post(self, post_id):
        post = self.get_post(post_id)
        if post is None:
            return False
        self.posts.remove(post)
        return True


network = SocialNetwork()
alice = User("Alice")
bob = User("Bob")


first = network.create_post(alice, "Hello!")

second = network.create_post(bob, "Learning Python")
first.like()
second.edit("Learning OOP")

for post in network.get_posts():
    post.show_info()

print(network.delete_post(first.id))
print(network.get_post(first.id))
