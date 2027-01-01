// Lesson 10: Nextflow Channels & Multi-Step Pipeline

params.fasta = "day04/proteins.fasta"

//Process 1: Count total sequences in the FASTA file
process COUNT_SEQUENCES {
    publishDir "day10/results", mode: 'copy'

    input:
    path fasta_file

    output:
    path "seq_count.txt"

    
    script:
    """

    echo "Total FASTA records:" > seq_count.txt
    grep -c "^>" ${fasta_file} >> seq_count.txt
    """

}

// Process 2: Extract sequence headers
process EXTRACT_HEADERS {
    publishDir "day10/results", mode: 'copy'

    input:
    path fasta_file

    output:
    path "headers.txt"

    script:
    """
    grep "^>" ${fasta_file} > headers.txt
    """
}

// Workflow: Connect input channel to both processes
workflow {
    input_ch = Channel.fromPath(params.fasta)
    COUNT_SEQUENCES(input_ch)
    EXTRACT_HEADERS(input_ch)
}
