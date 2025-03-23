from sqlalchemy.orm import class_mapper

def orm_to_json(orm_object):
    return {column.key: getattr(orm_object, column.key) for column in class_mapper(orm_object.__class__).columns}
