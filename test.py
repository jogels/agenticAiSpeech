import requests
import json
import os
import time

class OllamaAgent:
    """
    Kelas untuk membuat AI agentic menggunakan Ollama.
    """
    def __init__(self, model="llama3", base_url="http://localhost:11434", options=None):
        """
        Inisialisasi OllamaAgent.
        
        Args:
            model (str): Model Ollama yang akan digunakan (default: llama3)
            base_url (str): URL dasar API Ollama (default: http://localhost:11434)
            options (dict): Opsi tambahan untuk Ollama API (default: None)
                - num_ctx: Jumlah token konteks (default: 4096)
                - num_gpu: Jumlah GPU yang digunakan (default: 1)
                - num_thread: Jumlah thread CPU (default: 4)
                - temperature: Suhu sampling (default: 0.8)
                - top_p: Top-p sampling (default: 0.9)
                - top_k: Top-k sampling (default: 40)
                - repeat_penalty: Penalti pengulangan (default: 1.1)
                - seed: Seed untuk generasi (default: 0)
        """
        self.model = model
        self.base_url = base_url
        self.api_url = f"{base_url}/api/generate"
        self.history = []
        self.tools = {}
        self.system_prompt = ""
        
        # Default options untuk kecepatan optimal
        self.options = {
            "num_ctx": 4096,      # Konteks yang lebih besar
            "num_gpu": 1,        # Gunakan 1 GPU
            "num_thread": 4,     # Gunakan 4 thread CPU
            "temperature": 0.7,   # Suhu yang lebih rendah untuk respons lebih deterministik
            "top_p": 0.9,        # Top-p sampling
            "top_k": 40,         # Top-k sampling
            "repeat_penalty": 1.1 # Penalti pengulangan
        }
        
        # Update dengan opsi yang diberikan pengguna
        if options:
            self.options.update(options)
        
    def set_system_prompt(self, system_prompt):
        """
        Mengatur system prompt untuk agen.
        
        Args:
            system_prompt (str): System prompt yang akan digunakan
        """
        self.system_prompt = system_prompt
        
    def register_tool(self, tool_name, tool_function, tool_description):
        """
        Mendaftarkan tool yang dapat digunakan oleh agen.
        
        Args:
            tool_name (str): Nama tool
            tool_function (callable): Fungsi yang akan dipanggil saat tool digunakan
            tool_description (str): Deskripsi tool
        """
        self.tools[tool_name] = {
            "function": tool_function,
            "description": tool_description
        }
        
    def _check_ollama_availability(self):
        """
        Memeriksa apakah Ollama tersedia.
        
        Returns:
            bool: True jika Ollama tersedia, False jika tidak
        """
        try:
            response = requests.get(f"{self.base_url}/api/tags")
            return response.status_code == 200
        except requests.exceptions.RequestException:
            return False
            
    def _send_request(self, prompt, stream=False):
        """
        Mengirim permintaan ke API Ollama.
        
        Args:
            prompt (str): Prompt yang akan dikirim ke model
            stream (bool): Apakah menggunakan streaming atau tidak
            
        Returns:
            dict: Respons dari API Ollama
        """
        if not self._check_ollama_availability():
            raise ConnectionError("Ollama tidak tersedia. Pastikan Ollama berjalan di URL yang benar.")
            
        # Menyiapkan payload untuk API Ollama
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": stream,
            "options": self.options
        }
        
        # Menambahkan system prompt jika ada
        if self.system_prompt:
            payload["system"] = self.system_prompt
            
        # Mengirim permintaan ke API Ollama
        try:
            response = requests.post(self.api_url, json=payload)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise ConnectionError(f"Gagal mengirim permintaan ke Ollama: {str(e)}")
            
    def _send_request_stream(self, prompt):
        """
        Mengirim permintaan streaming ke API Ollama.
        
        Args:
            prompt (str): Prompt yang akan dikirim ke model
            
        Yields:
            str: Potongan respons dari API Ollama
        """
        if not self._check_ollama_availability():
            raise ConnectionError("Ollama tidak tersedia. Pastikan Ollama berjalan di URL yang benar.")
            
        # Menyiapkan payload untuk API Ollama
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": True,
            "options": self.options
        }
        
        # Menambahkan system prompt jika ada
        if self.system_prompt:
            payload["system"] = self.system_prompt
            
        # Mengirim permintaan streaming ke API Ollama
        try:
            response = requests.post(self.api_url, json=payload, stream=True)
            response.raise_for_status()
            
            for line in response.iter_lines():
                if line:
                    chunk = json.loads(line)
                    yield chunk.get("response", "")
                    
                    # Jika sudah selesai, keluar dari loop
                    if chunk.get("done", False):
                        break
        except requests.exceptions.RequestException as e:
            raise ConnectionError(f"Gagal mengirim permintaan streaming ke Ollama: {str(e)}")
            
    def ask(self, prompt, stream=False):
        """
        Mengirim prompt ke model dan mendapatkan respons.
        
        Args:
            prompt (str): Prompt yang akan dikirim ke model
            stream (bool): Apakah menggunakan streaming atau tidak
            
        Returns:
            str: Respons dari model jika stream=False
            generator: Generator yang menghasilkan potongan respons jika stream=True
        """
        # Menambahkan prompt ke history
        self.history.append({"role": "user", "content": prompt})
        
        # Jika streaming diaktifkan, gunakan fungsi streaming
        if stream:
            return self._ask_stream(prompt)
        
        # Jika tidak streaming, gunakan fungsi biasa
        response_data = self._send_request(prompt, stream=False)
        response_text = response_data.get("response", "")
        
        # Menambahkan respons ke history
        self.history.append({"role": "assistant", "content": response_text})
        
        return response_text
    
    def _ask_stream(self, prompt):
        """
        Mengirim prompt ke model dan mendapatkan respons secara streaming.
        
        Args:
            prompt (str): Prompt yang akan dikirim ke model
            
        Yields:
            str: Potongan respons dari model
        """
        full_response = ""
        
        # Mendapatkan respons secara streaming
        for chunk in self._send_request_stream(prompt):
            full_response += chunk
            yield chunk
        
        # Menambahkan respons lengkap ke history
        self.history.append({"role": "assistant", "content": full_response})
        
    def format_prompt_with_history(self, prompt):
        """
        Memformat prompt dengan history percakapan.
        
        Args:
            prompt (str): Prompt yang akan dikirim ke model
            
        Returns:
            str: Prompt yang telah diformat dengan history
        """
        formatted_prompt = ""
        
        # Menambahkan history ke prompt
        for message in self.history:
            role = message["role"]
            content = message["content"]
            
            if role == "user":
                formatted_prompt += f"User: {content}\n"
            elif role == "assistant":
                formatted_prompt += f"Assistant: {content}\n"
            elif role == "system":
                # System prompt biasanya tidak ditambahkan ke formatted prompt
                # karena sudah ditangani oleh API Ollama
                pass
        
        # Menambahkan prompt baru
        formatted_prompt += f"User: {prompt}\nAssistant: "
        
        return formatted_prompt
        
    def parse_tool_calls(self, response_text):
        """
        Mengurai respons untuk menemukan pemanggilan tool.
        
        Args:
            response_text (str): Respons dari model
            
        Returns:
            list: Daftar pemanggilan tool yang ditemukan
        """
        tool_calls = []
        
        # Pola regex untuk mendeteksi pemanggilan tool dalam format JSON
        import re
        tool_pattern = r'\{\s*"tool"\s*:\s*"([^"]+)"[^\}]*\}'  # Pola dasar untuk mendeteksi JSON tool call
        
        # Mencari semua pemanggilan tool dalam respons
        matches = re.finditer(tool_pattern, response_text)
        
        for match in matches:
            try:
                # Mencoba mengurai JSON dari pemanggilan tool
                tool_text = match.group(0)
                tool_data = json.loads(tool_text)
                
                # Memastikan data tool valid
                if "tool" in tool_data and "params" in tool_data:
                    tool_calls.append(tool_data)
            except json.JSONDecodeError:
                # Jika gagal mengurai JSON, lewati
                continue
                
        return tool_calls
    
    def execute_tool(self, tool_call):
        """
        Menjalankan tool berdasarkan pemanggilan tool.
        
        Args:
            tool_call (dict): Data pemanggilan tool
            
        Returns:
            any: Hasil dari eksekusi tool
        """
        tool_name = tool_call.get("tool")
        tool_params = tool_call.get("params", {})
        
        # Memeriksa apakah tool terdaftar
        if tool_name not in self.tools:
            return f"Error: Tool '{tool_name}' tidak terdaftar."
        
        # Mendapatkan fungsi tool
        tool_function = self.tools[tool_name]["function"]
        
        # Menjalankan fungsi tool dengan parameter
        try:
            result = tool_function(**tool_params)
            return result
        except Exception as e:
            return f"Error saat menjalankan tool '{tool_name}': {str(e)}"
    
    def run_agent(self, prompt, max_iterations=5):
        """
        Menjalankan agen dengan kemampuan untuk menggunakan tools.
        
        Args:
            prompt (str): Prompt awal untuk agen
            max_iterations (int): Jumlah maksimum iterasi
            
        Returns:
            str: Respons akhir dari agen
        """
        current_prompt = prompt
        iteration = 0
        final_response = ""
        
        while iteration < max_iterations:
            # Mendapatkan respons dari model
            response = self.ask(current_prompt)
            
            # Mencari pemanggilan tool dalam respons
            tool_calls = self.parse_tool_calls(response)
            
            # Jika tidak ada pemanggilan tool, kembalikan respons
            if not tool_calls:
                final_response = response
                break
            
            # Menjalankan semua tool yang dipanggil
            tool_results = []
            for tool_call in tool_calls:
                tool_name = tool_call.get("tool")
                result = self.execute_tool(tool_call)
                tool_results.append({"tool": tool_name, "result": result})
            
            # Memformat hasil tool untuk prompt berikutnya
            tool_results_text = json.dumps(tool_results, indent=2)
            current_prompt = f"Berikut adalah hasil dari pemanggilan tool sebelumnya:\n{tool_results_text}\n\nBerdasarkan hasil tersebut, lanjutkan respons Anda."
            
            iteration += 1
        
        return final_response


# Contoh penggunaan
def main():
    """
    Contoh penggunaan OllamaAgent.
    """
    # Inisialisasi agen
    agent = OllamaAgent(model="llama3", base_url="http://localhost:11434")
    
    # Mengatur system prompt
    agent.set_system_prompt("""
    Kamu adalah asisten AI yang membantu pengguna dengan berbagai tugas.
    Kamu dapat menggunakan tools yang tersedia untuk menyelesaikan tugas.
    Jika kamu perlu menggunakan tool, gunakan format berikut:
    {"tool": "nama_tool", "params": {"param1": "nilai1", "param2": "nilai2"}}
    """)
    
    # Mendaftarkan beberapa tool contoh
    def get_current_time():
        return time.strftime("%Y-%m-%d %H:%M:%S")
    
    def calculate(expression):
        try:
            return eval(expression)
        except Exception as e:
            return f"Error: {str(e)}"
    
    # Mendaftarkan tools
    agent.register_tool(
        "get_time",
        get_current_time,
        "Mendapatkan waktu saat ini dalam format YYYY-MM-DD HH:MM:SS"
    )
    
    agent.register_tool(
        "calculate",
        calculate,
        "Menghitung ekspresi matematika. Contoh: 2 + 2, 3 * 5, dll."
    )
    
    # Contoh penggunaan tanpa agentic (hanya tanya jawab biasa)
    print("=== Contoh Tanya Jawab Biasa ===")
    response = agent.ask("Apa itu Python?")
    print(f"Prompt: Apa itu Python?")
    print(f"Respons: {response}")
    print()
    
    # Contoh penggunaan dengan streaming
    print("=== Contoh Streaming ===")
    print(f"Prompt: Ceritakan tentang kecerdasan buatan.")
    print("Respons: ", end="")
    for chunk in agent.ask("Ceritakan tentang kecerdasan buatan.", stream=True):
        print(chunk, end="", flush=True)
    print("\n")
    
    # Contoh penggunaan dengan agentic (menggunakan tools)
    print("=== Contoh Penggunaan Tools ===")
    prompt = "Berapa hasil dari 25 * 4? Lalu, berikan waktu saat ini."
    print(f"Prompt: {prompt}")
    response = agent.run_agent(prompt)
    print(f"Respons Akhir: {response}")


if __name__ == "__main__":
    # Menjalankan contoh penggunaan
    try:
        main()
    except ConnectionError as e:
        print(f"Error: {str(e)}")
        print("Pastikan Ollama berjalan di http://localhost:11434")
        print("Anda dapat mengunduh dan menginstal Ollama dari https://ollama.ai/")
    except Exception as e:
        print(f"Error: {str(e)}")


"""
Dokumentasi Penggunaan OllamaAgent

1. Instalasi dan Persiapan
   - Pastikan Ollama sudah terinstal dan berjalan di komputer Anda
   - Unduh Ollama dari https://ollama.ai/
   - Pastikan model yang ingin digunakan sudah diunduh di Ollama
     (contoh: `ollama pull llama3`)

2. Penggunaan Dasar
   - Inisialisasi OllamaAgent dengan model yang diinginkan
   - Gunakan metode ask() untuk tanya jawab sederhana
   - Gunakan parameter stream=True untuk respons streaming

3. Penggunaan Agentic (dengan Tools)
   - Daftarkan tools menggunakan register_tool()
   - Gunakan metode run_agent() untuk menjalankan agen dengan kemampuan menggunakan tools
   - Format pemanggilan tool dalam respons model: {"tool": "nama_tool", "params": {"param1": "nilai1"}}

4. Tips Penggunaan
   - Gunakan system prompt yang jelas untuk mengarahkan perilaku model
   - Batasi jumlah iterasi dalam run_agent() untuk menghindari loop tak terbatas
   - Pastikan tools yang didaftarkan memiliki penanganan error yang baik

5. Contoh System Prompt untuk Agentic
   ```
   Kamu adalah asisten AI yang membantu pengguna dengan berbagai tugas.
   Kamu dapat menggunakan tools yang tersedia untuk menyelesaikan tugas.
   
   Tools yang tersedia:
   - get_time: Mendapatkan waktu saat ini
   - calculate: Menghitung ekspresi matematika
   
   Jika kamu perlu menggunakan tool, gunakan format berikut:
   {"tool": "nama_tool", "params": {"param1": "nilai1", "param2": "nilai2"}}
   ```
"""