from flask import Flask, request, jsonify
import requests
import time

app = Flask(__name__)

# Owner info
OWNER_NAME = "Nobita"
OWNER_USERNAME = "@NobitaaPromoNx"

# Original API endpoint
ORIGINAL_API = "https://bronx-tg-king.vercel.app/tg"

@app.route('/api/tg', methods=['GET'])
def get_telegram_info():
    """Main API endpoint - Converts Telegram UserID to Phone Number"""
    
    query = request.args.get('query')
    key = request.args.get('key', 'BRONXop')
    
    if not query:
        return jsonify({
            "status": "error",
            "message": "Missing 'query' parameter",
            "owner": OWNER_USERNAME,
            "usage": "/api/tg?query=7530266953"
        }), 400
    
    start_time = time.time()
    
    try:
        # Call original API
        response = requests.get(
            ORIGINAL_API,
            params={'key': key, 'query': query},
            timeout=30
        )
        
        if response.status_code != 200:
            return jsonify({
                "status": "error",
                "message": f"Original API error: {response.status_code}",
                "owner": OWNER_USERNAME
            }), response.status_code
        
        original_data = response.json()
        end_time = time.time()
        
        # Format response with Nobita as owner
        formatted_response = {
            "status": "success",
            "owner": OWNER_NAME,
            "owner_username": OWNER_USERNAME,
            "credit": "Nobita API",
            "developer": OWNER_NAME,
            "method": original_data.get('method', 'query_direct_id'),
            "query_input": query,
            "resolved_id": original_data.get('resolved_id'),
            "query_time_ms": round((end_time - start_time) * 1000, 2),
            "telegram_info": original_data.get('telegram_info'),
            "number_details": original_data.get('number_details')
        }
        
        return jsonify(formatted_response)
        
    except requests.exceptions.Timeout:
        return jsonify({
            "status": "error",
            "message": "Request timeout",
            "owner": OWNER_USERNAME
        }), 504
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e),
            "owner": OWNER_USERNAME
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "owner": OWNER_NAME,
        "service": "TG to Phone Number API"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)
