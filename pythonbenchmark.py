import subprocess
import json

def run_pyperformance_benchmark(folder="pybench", output_file="results.json", benchmarks="nbody,pidigits,scimark"):
    """
    Runs a pyperformance benchmark and saves the results to a JSON file.
    
    Args:
        output_file (str): The name of the file to save the benchmark results.
        folder (str): The name of the S3 folder to save the benchmark results.
        benchmarks (str): The name of the benchmarks to run (comma-separated).
    """
    command = ["pyperformance", "run", "-b", benchmarks, "-m", "-o", output_file]

    try:
        # Run the pyperformance command
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        faasr_log("pyperformance command executed successfully.")
        faasr_log("Stdout:", result.stdout)
        faasr_log("Stderr:", result.stderr)
        faasr_put_file(local_file=output_file, remote_folder=folder, remote_file=output_file)

    except subprocess.CalledProcessError as e:
        faasr_log(f"Error running pyperformance: {e}")
        faasr_log("Command:", e.cmd)
        faasr_log("Return Code:", e.returncode)
        faasr_log("Stdout:", e.stdout)
        faasr_log("Stderr:", e.stderr)
    except FileNotFoundError:
        faasr_log("Error: pyperformance command not found. Ensure it's installed and in your PATH.")
    except json.JSONDecodeError:
        faasr_log(f"Error decoding JSON from {output_file}. The output file might be corrupted or empty.")

