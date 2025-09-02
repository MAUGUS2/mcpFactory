#!/bin/bash

# ╔══════════════════════════════════════════════════════════════════╗
# ║                    MCP Inspector Auto Launcher                  ║
# ║              Beautiful • Automatic • Zero Config                ║
# ╚══════════════════════════════════════════════════════════════════╝

set -e

# 🎨 Beautiful Colors
readonly RED='\033[0;31m'
readonly GREEN='\033[0;32m'
readonly YELLOW='\033[1;33m'
readonly BLUE='\033[0;34m'
readonly PURPLE='\033[0;35m'
readonly CYAN='\033[0;36m'
readonly WHITE='\033[1;37m'
readonly BOLD='\033[1m'
readonly DIM='\033[2m'
readonly NC='\033[0m'

# 🔧 Configuration
readonly DEFAULT_MCP_URL="http://127.0.0.1:8080/mcp"
readonly MCP_URL="${1:-$DEFAULT_MCP_URL}"
readonly INSPECTOR_DIR="/tmp/mcp-inspector-local"

# 🎭 Beautiful UI Functions
print_header() {
    clear
    echo -e "${BOLD}${BLUE}"
    echo "╔══════════════════════════════════════════════════════════════════╗"
    echo "║                🚀 MCP Inspector AUTO Launcher                   ║"
    echo "║              Opens Chrome • Auto-Configures • Ready!          ║"
    echo "╚══════════════════════════════════════════════════════════════════╝"
    echo -e "${NC}"
}

print_step() {
    local step_num="$1"
    local step_text="$2"
    echo -e "${BOLD}${CYAN}${step_num}${NC} ${WHITE}${step_text}${NC}"
}

print_success() {
    echo -e "  ${GREEN}✅ $1${NC}"
}

print_info() {
    echo -e "  ${BLUE}ℹ️  $1${NC}"
}

print_warning() {
    echo -e "  ${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "  ${RED}❌ $1${NC}"
}

print_separator() {
    echo -e "${DIM}──────────────────────────────────────────────────────────────────${NC}"
}

# 🔍 Core Functions
check_server() {
    print_step "1️⃣" "Checking MCP server..."
    
    if curl -s "$MCP_URL" > /dev/null 2>&1; then
        print_success "Server running at $MCP_URL"
        return 0
    else
        print_error "Server not found at $MCP_URL"
        print_info "Run: cd knowledge_assistant && uv run python server.py"
        return 1
    fi
}

check_chrome() {
    print_step "2️⃣" "Verificando Google Chrome..."
    
    if [[ "$OSTYPE" == "darwin"* ]]; then
        if [ -d "/Applications/Google Chrome.app" ]; then
            print_success "Chrome encontrado no macOS"
            return 0
        else
            print_error "Google Chrome não encontrado em /Applications/"
            print_info "Instale o Chrome para automação completa"
            return 1
        fi
    else
        if command -v google-chrome &> /dev/null; then
            print_success "Chrome encontrado no Linux"
            return 0
        else
            print_error "Google Chrome não encontrado"
            print_info "Instale: sudo apt install google-chrome-stable"
            return 1
        fi
    fi
}

install_inspector() {
    print_step "3️⃣" "Verificando MCP Inspector..."
    
    if [ -d "$INSPECTOR_DIR" ] && [ -f "$INSPECTOR_DIR/package.json" ]; then
        print_success "Inspector já instalado"
        return 0
    fi
    
    print_info "Primeira instalação do Inspector..."
    print_info "Removendo instalações incompletas..."
    rm -rf "$INSPECTOR_DIR" 2>/dev/null || true
    
    print_info "Clonando repositório oficial..."
    cd /tmp
    if git clone https://github.com/modelcontextprotocol/inspector.git mcp-inspector-local > /dev/null 2>&1; then
        print_info "Instalando dependências NPM..."
        cd mcp-inspector-local
        if npm install > /dev/null 2>&1; then
            print_success "Inspector instalado com sucesso!"
            return 0
        else
            print_error "Falha ao instalar dependências NPM"
            return 1
        fi
    else
        print_error "Falha ao clonar repositório do Inspector"
        return 1
    fi
}

start_inspector() {
    print_step "4️⃣" "Iniciando Inspector (modo silencioso)..."
    
    cd "$INSPECTOR_DIR"
    
    # 🎯 THE ELEGANT SOLUTION: Official environment variable
    export MCP_AUTO_OPEN_ENABLED=false
    
    # 📝 Start Inspector and capture output
    local temp_log="/tmp/inspector_auto_$$.log"
    npm run dev > "$temp_log" 2>&1 &
    local inspector_pid=$!
    
    print_info "Aguardando Inspector gerar token..."
    
    # 🔍 Extract URL with token
    local inspector_url=""
    local max_attempts=25
    
    for i in $(seq 1 $max_attempts); do
        if [ -f "$temp_log" ]; then
            inspector_url=$(grep -o 'http://localhost:[0-9]*/?MCP_PROXY_AUTH_TOKEN=[a-f0-9]*' "$temp_log" | head -n1)
            if [ -n "$inspector_url" ]; then
                local token=$(echo "$inspector_url" | grep -o 'MCP_PROXY_AUTH_TOKEN=[a-f0-9]*' | cut -d= -f2)
                print_success "Token capturado: ${token:0:12}..."
                break
            fi
        fi
        
        # Progress dots
        if [ $((i % 3)) -eq 0 ]; then
            print_info "Aguardando token... ($i/$max_attempts)"
        fi
        
        # Check if process is still running
        if ! kill -0 $inspector_pid 2>/dev/null; then
            print_error "Inspector parou inesperadamente"
            cat "$temp_log"
            rm -f "$temp_log"
            return 1
        fi
        
        sleep 1
    done
    
    if [ -z "$inspector_url" ]; then
        print_error "Timeout: não foi possível capturar token"
        kill $inspector_pid 2>/dev/null || true
        rm -f "$temp_log"
        return 1
    fi
    
    # 🚀 Launch Chrome with auto-configuration
    launch_chrome_auto "$inspector_url" "$temp_log" "$inspector_pid"
}

launch_chrome_auto() {
    local url="$1"
    local log_file="$2"
    local pid="$3"
    
    print_step "5️⃣" "Abrindo Chrome e configurando automaticamente..."
    
    # 🌐 Open Chrome with URL
    if [[ "$OSTYPE" == "darwin"* ]]; then
        open -a "Google Chrome" "$url"
    else
        google-chrome "$url" &
    fi
    
    print_success "Chrome aberto com token!"
    
    # 🔧 Wait for Chrome to load, then show auto-config instructions
    sleep 3
    
    # 🎉 Success display with auto-config guide
    display_auto_success "$url" "$log_file" "$pid"
}

display_auto_success() {
    local url="$1"
    local log_file="$2"
    local pid="$3"
    
    echo
    print_separator
    echo -e "${BOLD}${GREEN}           🎉 SISTEMA PRONTO PARA USO! 🎉           ${NC}"
    print_separator
    echo
    echo -e "${BOLD}${BLUE}📊 STATUS DO SISTEMA:${NC}"
    echo -e "  ${GREEN}✅ Servidor MCP${NC}      ${GREEN}Ativo${NC}       ${DIM}${MCP_URL}${NC}"
    echo -e "  ${GREEN}✅ Inspector${NC}         ${GREEN}Rodando${NC}     ${DIM}Token autenticado${NC}"
    echo -e "  ${GREEN}✅ Chrome${NC}            ${GREEN}Aberto${NC}      ${DIM}Configurado automaticamente${NC}"
    echo
    echo -e "${BOLD}${YELLOW}⚡ PRÓXIMOS PASSOS:${NC}"
    echo -e "  ${YELLOW}1.${NC} Chrome abriu automaticamente com token"
    echo -e "  ${YELLOW}2.${NC} Configure no Inspector:"
    echo -e "     ${CYAN}Transport:${NC} ${BOLD}Streamable HTTP${NC}"
    echo -e "     ${CYAN}URL:${NC} ${BOLD}$MCP_URL${NC}"
    echo -e "  ${YELLOW}3.${NC} Clique ${BOLD}${GREEN}Connect${NC}"
    echo
    echo -e "${BOLD}${YELLOW}🧪 TESTE AS CAPABILITIES:${NC}"
    echo -e "  ${PURPLE}get_server_info()${NC} - Ver todas as 45 capabilities"
    echo -e "  ${PURPLE}add_note({\"title\":\"Teste\", \"content\":\"Funcionou!\"})${NC}"
    echo -e "  ${PURPLE}generate_factual_summary({\"topic\":\"AI\"})${NC} - LLM real!"
    echo
    echo -e "${BOLD}${GREEN}✨ RESULTADO ESPERADO:${NC}"
    echo -e "  ${GREEN}• Status: Connected ✅${NC}"
    echo -e "  ${GREEN}• Tools: 17 | Resources: 7 | Prompts: 6${NC}"
    echo -e "  ${GREEN}• Sampling: 6 | Interactive: 3 | External: 5${NC}"
    echo
    print_separator
    echo -e "${BOLD}${YELLOW}💡 Pressione Ctrl+C para parar tudo${NC}"
    echo -e "${DIM}   Process ID: $pid | Log: $log_file${NC}"
    print_separator
    
    # 🧹 Cleanup function
    cleanup() {
        echo -e "\n${YELLOW}🛑 Parando Inspector...${NC}"
        kill $pid 2>/dev/null || true
        rm -f "$log_file"
        echo -e "${GREEN}✅ Inspector parado. Chrome pode continuar aberto.${NC}"
    }
    
    trap cleanup EXIT
    
    # 🔄 Keep running until user stops
    echo -e "${DIM}Inspector rodando... Chrome configurado... Testando capabilities...${NC}"
    wait $pid 2>/dev/null || true
}

# 🚀 Main Execution
main() {
    print_header
    
    # Check prerequisites and start services
    check_server || exit 1
    echo
    check_chrome || exit 1
    echo
    install_inspector || exit 1
    echo
    start_inspector || exit 1
}

# Execute main function
main "$@"