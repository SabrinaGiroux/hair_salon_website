# Users

## Get all users

`GET` `/api/users/`

Response (200 - OK)
```
[
  {
    "user_id": "1",
    "is_active": 0,
    "user_type": "admin_user",
    "access_level": 2,
    "username": "user_manager1",
    "email": "email@example.com",
    "name": "user",
    "user_image": "",
    "phone_number": "438-459-1206",
    "address": "123, Main St, Montréal, CA",
    "age": 28,
    "pay_rate": 20.00,
    "specialty": "none",
    "warnings": 0,
    "is_blocked": false
  },
  {
    "user_id": "2",
    "is_active": 1,
    "user_type": "client",
    "access_level": 0,
    "username": "Mike123",
    "email": "mike.johnson@gmail.com",
    "name": "Mike Johnson",
    "user_image": "profile2.jpg",
    "phone_number": "514-111-2222",
    "address": "456 Elm St, Laval, CA",
    "age": 35,
    "pay_rate": null,
    "specialty": null,
    "warnings": 1,
    "is_blocked": false
  },
  {
    "user_id": "3",
    "is_active": 1,
    "user_type": "staff",
    "access_level": 0,
    "username": "EmmaSmith",
    "email": "emma@smith.com",
    "name": "Emma Smith",
    "user_image": "my_profile_picture.png",
    "phone_number": "450-333-4444",
    "address": "789 Blvd, Brossard, CA",
    "age": 42,
    "pay_rate": 25.50,
    "specialty": "hairdresser",
    "warnings": 0,
    "is_blocked": false
  }
]
```

Response (204 - No Content)
```
{
  "message": "No users found"
}
```

## Get a specific user

`GET` `/api/users/:id`

Response (200 - OK)
```
{
  "user_id": "3",
  "is_active": 1,
  "user_type": "staff",
  "access_level": 0,
  "username": "EmmaSmith",
  "email": "emma@smith.com",
  "name": "Emma Smith",
  "user_image": "my_profile_picture.png",
  "phone_number": "450-333-4444",
  "address": "789 Blvd, Brossard, CA",
  "age": 42,
  "pay_rate": 25.50,
  "specialty": "hairdresser",
  "warnings": 0,
  "is_blocked": false
}
```

Response (404 - Not Found)
```
{
  "message": "User not found"
}
```

## Modify a user's account

`PUT` `/api/users/:id`

Body
```
{
  "phone_number": "450-987-6543",
  "specialty": "senior stylist"
}
```

Response (200 - OK)
```
{
  "user_id": "3",
  "is_active": 1,
  "user_type": "staff",
  "access_level": 0,
  "username": "EmmaSmith",
  "email": "emma@smith.com",
  "name": "Emma Smith",
  "user_image": "my_profile_picture.png",
  "phone_number": "450-987-6543",
  "address": "789 Blvd, Brossard, CA",
  "age": 42,
  "pay_rate": 25.50,
  "specialty": "senior stylist",
  "warnings": 0,
  "is_blocked": false
}
```

Response (404 - Not Found)
```
{
  "message": "User not found"
}
```

Response (400 - Bad Request)
```
{
  "message": "Given field(s) cannot be modified"
}
```

## Delete a user

`DELETE` `/api/users/:id`

Response (200 - OK)
```
{
  "message": "Account successfully deleted"
}
```

Response (404 - Not Found)
```
{
  "message": "User not found"
}
```

Response (403 - Forbidden)
Only admins or the specific user can delete the user's account
```
{
  "message": "Forbidden - Admin privileges required."
}
```
---

## Create a user

`POST` `/api/users/`

Body
```
{
  "is_active": 0,
  "user_type": "staff",
  "access_level": 0,
  "username": "JaneDoe",
  "email": "jane.doe@yahoo.com",
  "name": "Jane Doe",
  "user_image": "my_profile_picture.png",
  "password" : "scrypt:32768:8:1$LaamFZo2AWIncxx4$42e245f156b0"
  "phone_number": "438-987-6543",
  "address": "789 Blvd, Montreal, CA",
  "age": 21,
  "pay_rate": 19.75,
  "specialty": "Manicurist",
  "warnings": 0,
  "is_blocked": false
}
```

Response  (201 - Created)
```
{
  "user_id": "4"
}
```

Response  (400 - Bad Request)
```
{
  "message" : "Invalid request body",
  "details" : {
    "email" : "Invalid email format"
  }
}
```

Response  (409 - Conflict)
```
{
  "message" : "User could not be created",
  "error" : "Username or email already exists"
}
```
---