import logging
logger = logging.getLogger(__name__)

from .models import get_db_connection, tables

async def get_table_data(table_idx, column=None, column_value=None):
    conn = await get_db_connection()
    table_name = list((tables[str(table_idx)]).keys())[0]
    try:
        if column:
            result = await conn.fetch(
                f"SELECT * FROM {table_name} WHERE {column} = $1", column_value
            )
        else:
            result = await conn.fetch(
                f"SELECT * FROM {table_name}"
            )
        return result
    finally:
        await conn.close()

async def update_table_data(
        table_idx, changed_column, changed_column_data, set_status, condition_column, condition_column_data
):
    conn = await get_db_connection()
    table_name = list((tables[str(table_idx)]).keys())[0]
    try:
        if set_status:
            query = (
                f"UPDATE {table_name} SET {changed_column} = $1 WHERE {condition_column} = $2"
            )
        else:
            query = (
                f"UPDATE {table_name} SET {changed_column} = {changed_column} + $1 WHERE {condition_column} = $2"
            )

        await conn.execute(query, changed_column_data, condition_column_data)

    finally:
        print(f"update_table_data: table_idx {table_idx}\n{changed_column} {changed_column_data} {set_status} {condition_column} {condition_column_data}")
        await conn.close()


async def add_table_data(table_idx, data: dict):
    conn = await get_db_connection()
    table_name = list((tables[str(table_idx)]).keys())[0]
    try:
        columns = ', '.join(data.keys())
        placeholders = ', '.join([f'${i + 1}' for i in range(len(data))])
        values = list(data.values())
        result = await conn.fetchrow(
            f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders}) RETURNING id",
            *values
        )
        try:
            inserted_id = result['id'] if result else None
            return inserted_id
        except Exception as e:
            print(f"ERR: {e}")
            pass

    except Exception as e:
        logger.info(f"Error adding data to table {table_name}: {e}")
        raise
    finally:
        print(f"add_table_data: table_idx {table_idx}\n{data}")
        await conn.close()

async def delete_table_data(table_idx, find_column=None, column_value=None):
    conn = await get_db_connection()
    table_name = list((tables[str(table_idx)]).keys())[0]
    try:
        if not find_column:
            query = f"DELETE FROM {table_name}"
            await conn.execute(query)
        else:
            query = f"DELETE FROM {table_name} WHERE {find_column} = $1"
            await conn.execute(query, column_value)
    finally:
        await conn.close()
    print(f"DELETE DATA: {table_name}")