{% macro dbt_utils_generate_surrogate_key(field_list) -%}
    md5(concat_ws('|', {% for field in field_list %}cast({{ field }} as text){% if not loop.last %}, {% endif %}{% endfor %}))
{%- endmacro %}
