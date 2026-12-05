from kubernetes import client, config

# connect to k8s
config.load_kube_config()
vi = client.CoreV1Api()

def check_pod(namespace, pod_name):
    pod = vi.read_namespaced_pod(pod_name, namespace)

    # check pod status
    if pod.status.phase != "Running":
        print("Alert: Pod is not running!")
        return
    
    if container.restart_count > 3:
        print(f"Alert {container.name} restarting!")
        return
    
    print("Pod is healthy!")

check_pod("default", "my-pod")    


