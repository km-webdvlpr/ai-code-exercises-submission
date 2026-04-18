from datetime import datetime


VALID_REPORT_TYPES = {"summary", "detailed", "forecast"}
VALID_OUTPUT_FORMATS = {"pdf", "excel", "html", "json"}


def generate_sales_report(
    sales_data,
    report_type="summary",
    date_range=None,
    filters=None,
    grouping=None,
    include_charts=False,
    output_format="pdf",
):
    """
    Generate a comprehensive sales report based on provided data and parameters.

    Parameters:
    - sales_data: List of sales transactions
    - report_type: 'summary', 'detailed', or 'forecast'
    - date_range: Dict with 'start' and 'end' dates
    - filters: Dict of filters to apply
    - grouping: How to group data ('product', 'category', 'customer', 'region')
    - include_charts: Whether to include charts/visualizations
    - output_format: 'pdf', 'excel', 'html', or 'json'

    Returns:
    - Report data or file path depending on output_format
    """
    _validate_inputs(sales_data, report_type, output_format)

    filtered_sales = _apply_date_range(sales_data, date_range)
    filtered_sales = _apply_filters(filtered_sales, filters)

    if not filtered_sales:
        print("Warning: No data matches the specified criteria")
        return _build_empty_result(report_type, output_format)

    summary = _calculate_summary(filtered_sales)
    report_data = _build_base_report(report_type, date_range, filters, summary, filtered_sales)

    grouped_data = _group_sales(filtered_sales, grouping)
    if grouping:
        report_data["grouping"] = _build_grouping_section(grouping, grouped_data, summary["total_sales"])

    if report_type == "detailed":
        report_data["transactions"] = _build_detailed_transactions(filtered_sales)

    if report_type == "forecast":
        report_data["forecast"] = _build_forecast_section(filtered_sales)

    if include_charts:
        report_data["charts"] = _build_charts_section(filtered_sales, grouping, grouped_data)

    return _format_report_output(report_data, output_format, include_charts)


def _validate_inputs(sales_data, report_type, output_format):
    if not sales_data or not isinstance(sales_data, list):
        raise ValueError("Sales data must be a non-empty list")

    if report_type not in VALID_REPORT_TYPES:
        raise ValueError("Report type must be 'summary', 'detailed', or 'forecast'")

    if output_format not in VALID_OUTPUT_FORMATS:
        raise ValueError("Output format must be 'pdf', 'excel', 'html', or 'json'")


def _apply_date_range(sales_data, date_range):
    if not date_range:
        return list(sales_data)

    if "start" not in date_range or "end" not in date_range:
        raise ValueError("Date range must include 'start' and 'end' dates")

    start_date = datetime.strptime(date_range["start"], "%Y-%m-%d")
    end_date = datetime.strptime(date_range["end"], "%Y-%m-%d")

    if start_date > end_date:
        raise ValueError("Start date cannot be after end date")

    filtered_data = []
    for sale in sales_data:
        sale_date = datetime.strptime(sale["date"], "%Y-%m-%d")
        if start_date <= sale_date <= end_date:
            filtered_data.append(sale)

    return filtered_data


def _apply_filters(sales_data, filters):
    filtered_data = list(sales_data)

    if not filters:
        return filtered_data

    for key, value in filters.items():
        if isinstance(value, list):
            filtered_data = [sale for sale in filtered_data if sale.get(key) in value]
        else:
            filtered_data = [sale for sale in filtered_data if sale.get(key) == value]

    return filtered_data


def _build_empty_result(report_type, output_format):
    if output_format == "json":
        return {"message": "No data matches the specified criteria", "data": []}
    return _generate_empty_report(report_type, output_format)


def _calculate_summary(sales_data):
    total_sales = sum(sale["amount"] for sale in sales_data)
    avg_sale = total_sales / len(sales_data)
    max_sale = max(sales_data, key=lambda sale: sale["amount"])
    min_sale = min(sales_data, key=lambda sale: sale["amount"])

    return {
        "total_sales": total_sales,
        "transaction_count": len(sales_data),
        "average_sale": avg_sale,
        "max_sale": {
            "amount": max_sale["amount"],
            "date": max_sale["date"],
            "details": max_sale,
        },
        "min_sale": {
            "amount": min_sale["amount"],
            "date": min_sale["date"],
            "details": min_sale,
        },
    }


def _build_base_report(report_type, date_range, filters, summary, sales_data):
    return {
        "report_type": report_type,
        "date_generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "date_range": date_range,
        "filters": filters,
        "summary": summary,
    }


def _group_sales(sales_data, grouping):
    if not grouping:
        return {}

    grouped_data = {}
    for sale in sales_data:
        key = sale.get(grouping, "Unknown")
        if key not in grouped_data:
            grouped_data[key] = {"count": 0, "total": 0, "items": []}

        grouped_data[key]["count"] += 1
        grouped_data[key]["total"] += sale["amount"]
        grouped_data[key]["items"].append(sale)

    for key, data in grouped_data.items():
        data["average"] = data["total"] / data["count"]

    return grouped_data


def _build_grouping_section(grouping, grouped_data, total_sales):
    grouping_section = {"by": grouping, "groups": {}}

    for key, data in grouped_data.items():
        grouping_section["groups"][key] = {
            "count": data["count"],
            "total": data["total"],
            "average": data["average"],
            "percentage": (data["total"] / total_sales) * 100,
        }

    return grouping_section


def _build_detailed_transactions(sales_data):
    transactions = []

    for sale in sales_data:
        transaction = dict(sale)

        if "tax" in sale and "amount" in sale:
            transaction["pre_tax"] = sale["amount"] - sale["tax"]

        if "cost" in sale and "amount" in sale:
            transaction["profit"] = sale["amount"] - sale["cost"]
            transaction["margin"] = (transaction["profit"] / sale["amount"]) * 100

        transactions.append(transaction)

    return transactions


def _build_forecast_section(sales_data):
    monthly_sales = {}

    for sale in sales_data:
        sale_date = datetime.strptime(sale["date"], "%Y-%m-%d")
        month_key = f"{sale_date.year}-{sale_date.month:02d}"
        monthly_sales[month_key] = monthly_sales.get(month_key, 0) + sale["amount"]

    sorted_months = sorted(monthly_sales.keys())
    monthly_growth = {}

    for index in range(1, len(sorted_months)):
        previous_month = sorted_months[index - 1]
        current_month = sorted_months[index]
        previous_amount = monthly_sales[previous_month]
        current_amount = monthly_sales[current_month]

        if previous_amount > 0:
            monthly_growth[current_month] = ((current_amount - previous_amount) / previous_amount) * 100

    growth_values = list(monthly_growth.values())
    average_growth_rate = sum(growth_values) / len(growth_values) if growth_values else 0

    projected_sales = {}
    if sorted_months:
        last_month = sorted_months[-1]
        last_amount = monthly_sales[last_month]
        year, month = map(int, last_month.split("-"))

        for _ in range(3):
            month += 1
            if month > 12:
                month = 1
                year += 1

            forecast_month = f"{year}-{month:02d}"
            forecast_amount = last_amount * (1 + (average_growth_rate / 100))
            projected_sales[forecast_month] = forecast_amount
            last_amount = forecast_amount

    return {
        "monthly_sales": monthly_sales,
        "growth_rates": monthly_growth,
        "average_growth_rate": average_growth_rate,
        "projected_sales": projected_sales,
    }


def _build_charts_section(sales_data, grouping, grouped_data):
    charts = {"sales_over_time": _build_sales_over_time_chart(sales_data)}

    if grouping:
        charts[f"sales_by_{grouping}"] = _build_grouping_chart(grouped_data)

    return charts


def _build_sales_over_time_chart(sales_data):
    date_sales = {}
    for sale in sales_data:
        date_sales[sale["date"]] = date_sales.get(sale["date"], 0) + sale["amount"]

    chart = {"labels": [], "data": []}
    for date in sorted(date_sales.keys()):
        chart["labels"].append(date)
        chart["data"].append(date_sales[date])

    return chart


def _build_grouping_chart(grouped_data):
    chart = {"labels": [], "data": []}

    for key, data in grouped_data.items():
        chart["labels"].append(key)
        chart["data"].append(data["total"])

    return chart


def _format_report_output(report_data, output_format, include_charts):
    if output_format == "json":
        return report_data
    if output_format == "html":
        return _generate_html_report(report_data, include_charts)
    if output_format == "excel":
        return _generate_excel_report(report_data, include_charts)
    return _generate_pdf_report(report_data, include_charts)


def _generate_empty_report(report_type, output_format):
    # Generate an empty report file
    pass


def _generate_html_report(report_data, include_charts):
    # Generate HTML report
    pass


def _generate_excel_report(report_data, include_charts):
    # Generate Excel report
    pass


def _generate_pdf_report(report_data, include_charts):
    # Generate PDF report
    pass
