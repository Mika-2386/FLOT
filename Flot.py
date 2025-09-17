class Spaceship:
    def __init__(self, spaceship_id, name, type_, status):
        self.spaceship_id = spaceship_id
        self.name = name
        self.type_ = type_
        self.status = status

    def chang_status(self, new_status):
        self.status = new_status
       # print (f"Статус коробля '{self.name}' изменен на ' {self.status}'.")

    def to_dict(self):
        return {
            'spaceship_id': self.spaceship_id,
            'name': self.name,
            'type_': self.type_,
            'status': self.status
                }

class Mission:
    def __init__(self, mission_id, name, goal, status="planned"):
        self.mission_id = mission_id
        self.name = name
        self.goal = goal
        self.status = status
        self.spaceships = []

    def add_spaceship(self, spaceship):
        # if isinstance (spaceship, Spaceship):
        self.spaceships.append(spaceship)
            # print(f"Корабль '{spaceship.name}' добавлен в миссию '{self.name}'.")
        # else:
        #     print ("Объект не является колассом Spaceship.")

    # def list_spaceships(self):
    #     print (f"Корабль в миссии '{self.name}'.':")
    #     for ship in self.spaceships:
    #         print (f"- {self.name} (Статус: {self.status})")

    def to_dict(self):
        return {
            'mission_id': self.mission_id,
            'name': self.name,
            'goal': self.goal,
            'status': self.status,
            'spaceships': [ship.to_dict() for ship in self.spaceships]
                }


class CrewMember:
    def __init__(self, member_id, name, role):
        self.member_id = member_id
        self.name = name
        self.role = role

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'name': self.name,
            'role': self.role,
                  }

    # def __str__(self):
    #     return f"{self.name} (Роль: {self.role})"
