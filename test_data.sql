
INSERT INTO activities (id, name, parent_id) VALUES
  (1, 'Еда', NULL),
  (2, 'Автомобили', NULL),
  (3, 'Мясная продукция', 1),
  (4, 'Молочная продукция', 1),
  (5, 'Грузовые', 2),
  (6, 'Легковые', 2),
  (7, 'Запчасти', 6),
  (8, 'Аксессуары', 6);


INSERT INTO buildings (id, city, street, house_number, office_number, latitude, longitude) VALUES
  (1, 'Москва', 'Моховая', 11, 10, 55.755409, 37.611769),
  (2, 'Москва', 'Тверская', 4, 202, 55.758493, 37.613198),
  (3, 'Москва', 'Оружейный переулок', 41, 303, 55.773373, 37.605786);


INSERT INTO organizations (id, name, building_id) VALUES
  (1, 'Ферма Мясная', 1),
  (2, 'Молочный Рай', 1),
  (3, 'ГрузАвто Сервис', 2),
  (4, 'Легкович Центр', 2),
  (5, 'АвтоЗапчасти+Аксессуары', 2),
  (6, 'ПродуктМаркет', 3);


INSERT INTO phone_numbers (number, organization_id) VALUES
  ('+33111111111', 1),
  ('+33122222222', 2),
  ('+33133333333', 3),
  ('+33144444444', 4),
  ('+33155555555', 5),
  ('+33166666666', 6);


INSERT INTO organization_activity (organization_id, activity_id) VALUES
  (1, 3),
  (2, 4),
  (3, 5),
  (4, 6),
  (5, 7),
  (5, 8),
  (6, 3),
  (6, 4);
